"""Exercise the distributed EXE with retail and compact sources, then clean QA images."""
from pathlib import Path
import argparse,hashlib,json,shutil,struct,subprocess,sys,threading,zipfile
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'patcher'))
from engine import Disc,PatchError,apply,layout

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,required=True);args=ap.parse_args()
    source=args.source.resolve();data=ROOT/'patcher/patch-data.zip'
    temp=ROOT/'dist/verification-temp';assert not temp.exists();temp.mkdir()
    with zipfile.ZipFile(data) as z:metadata=json.loads(z.read('manifest.json'));descriptor=bytearray(z.read('descriptor.bin'))
    version=metadata['version'];exe=ROOT/f'dist/Rent-A-Hero-No1-Kr-Patcher-{version}.exe'
    expected=json.loads((ROOT/'docs/verification/patch-data.json').read_text(encoding='utf8'))
    report=dict(version=version,frozen_executable=True,tests=[],runs=[],executable_sha256=hashlib.sha256(exe.read_bytes()).hexdigest(),patch_bundle_sha256=hashlib.sha256(data.read_bytes()).hexdigest())
    startup=subprocess.STARTUPINFO();startup.dwFlags|=subprocess.STARTF_USESHOWWINDOW;startup.wShowWindow=0
    try:
        invalid=temp/'invalid.iso';invalid.write_bytes(bytes(128));destination=temp/'must-not-exist.iso'
        try:apply(invalid,destination,data)
        except PatchError:pass
        else:raise AssertionError('Invalid source accepted')
        assert not destination.exists();report['tests'].append('invalid ISO rejected without output')
        existing=temp/'existing.iso';existing.write_bytes(b'keep existing data')
        try:apply(source,existing,data)
        except PatchError:pass
        else:raise AssertionError('Existing destination accepted')
        assert existing.read_bytes()==b'keep existing data';report['tests'].append('existing destination preserved')
        try:apply(source,source,data)
        except PatchError:pass
        else:raise AssertionError('Source overwrite accepted')
        report['tests'].append('source overwrite rejected')
        event=threading.Event();event.set()
        try:apply(source,destination,data,cancel=event)
        except PatchError:pass
        else:raise AssertionError('Cancel ignored')
        assert not destination.exists();report['tests'].append('cancellation leaves no output')
        def run(input_path,kind):
            output=temp/(kind+'-result.iso');result=temp/(kind+'.json')
            p=subprocess.run([str(exe),'--source',str(input_path),'--output',str(output),'--report',str(result)],startupinfo=startup,timeout=1200)
            assert p.returncode==0,(kind,result.read_text(encoding='utf8'))
            r=json.loads(result.read_text(encoding='utf8'));assert r['target_sha256']==metadata['target_sha256'] and r['size']==metadata['target_size'] and r['source_files_verified']==1451 and r['patch_files_verified']==len(metadata['patches']) and r['source_preserved']
            assert r.get('added_files_verified',0)==len(metadata.get('additions',[]))
            r.pop('output');r['input_kind']=kind;report['runs'].append(r)
            print(kind,'EXE output SHA256:',r['target_sha256'],flush=True)
            assert output.resolve().parent==temp.resolve();output.unlink()
            return r
        first=run(source,'retail-full-iso');assert first['source_sha256']==expected['source_sha256']
        root,nodes,size=layout(metadata['source_files'],{});struct.pack_into('<II',descriptor,20,root['sector'],root['size'])
        compact=temp/'original-compact.xiso.iso';disc=Disc(source);files={e['path']:e for e in disc.entries if not e['directory']}
        try:
            with compact.open('xb') as f:
                f.truncate(size);f.seek(0x10000);f.write(descriptor)
                for n in nodes:
                    f.seek(n['sector']*2048)
                    if n['directory']:f.write(n['table'])
                    else:
                        e=files[n['path']]
                        for at in range(0,e['size'],4*1024*1024):f.write(disc.read(e['offset']+at,min(4*1024*1024,e['size']-at)))
        finally:disc.close()
        run(compact,'compact-xiso')
        if metadata.get('target_layout'):
            import copy
            patches={r['path']:r for r in metadata['patches']}
            fixed=metadata['target_layout']
            for kind in ('overlap','outside','missing-entry'):
                bad=copy.deepcopy(fixed)
                if kind=='overlap':bad[-1]['sector']=bad[0]['sector']
                elif kind=='outside':bad[-1]['sector']=metadata['target_size']//2048
                else:bad.pop()
                try:layout(metadata['source_files'],patches,metadata['additions'],bad,metadata['target_size'])
                except PatchError:pass
                else:raise AssertionError('Invalid fixed layout accepted: '+kind)
                report['tests'].append('fixed layout '+kind+' rejected')
            corrupt=Disc(compact)
            entry=next(e for e in corrupt.entries if e['path']=='DEFAULT.XBE');corrupt.close()
            with compact.open('r+b') as f:
                f.seek(entry['offset']+0x200);old=f.read(1);f.seek(-1,1);f.write(bytes([old[0]^1]))
            output=temp/'corrupt-must-not-exist.iso';failure=temp/'corrupt.json'
            p=subprocess.run([str(exe),'--source',str(compact),'--output',str(output),'--report',str(failure)],startupinfo=startup,timeout=1200)
            failed=json.loads(failure.read_text(encoding='utf8'))
            assert p.returncode!=0 and not output.exists() and 'DEFAULT.XBE' in failed['error']
            report['tests'].append('frozen EXE rejects modified original XBE without output')
        with source.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==expected['source_sha256']
        report.update(passed=True,all_outputs_match_reference=True,source_original_unchanged=True,temporary_images_removed=True)
    finally:
        assert temp.resolve().parent==(ROOT/'dist').resolve() and temp.name=='verification-temp'
        shutil.rmtree(temp)
    (ROOT/'docs/verification/patcher-exe.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('Patch EXE verified with full retail ISO and compact XISO; QA images removed',flush=True)

if __name__=='__main__':main()
