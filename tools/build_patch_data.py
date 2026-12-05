"""Create original-dependent deltas from the verified localization workspace."""
from pathlib import Path
import argparse,hashlib,json,sys,zipfile,zlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'patcher'))
from engine import Disc,layout

def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--project',type=Path,required=True);a=ap.parse_args()
    root=Path(__file__).resolve().parents[1];work=a.project.resolve()
    build=json.loads((work/'analysis/iso-build.json').read_text(encoding='utf8'))
    assert build['all_files_hash_verified'] and build['game_boot_tested']
    reference=Path(build['path']);assert sha(reference)==build['sha256']
    raw=Path(json.loads((work/'analysis/disc_manifest.json').read_text())['source'])
    original=work/'original';overlay=work/'output/runtime-prototype';disc=Disc(reference)
    packed={e['path']:e for e in disc.entries if not e['directory']};assert len(packed)==1451
    dirs=[p.relative_to(original).as_posix() for p in original.rglob('*') if p.is_dir()]
    rows=[];patches=[];output=root/'patcher/patch-data.zip'
    with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED,9) as z:
        z.writestr('descriptor.bin',disc.read(disc.base+0x10000,2048))
        for path in sorted(original.rglob('*')):
            if not path.is_file():continue
            name=path.relative_to(original).as_posix();old=path.read_bytes();h=hashlib.sha256(old).hexdigest()
            rows.append(dict(path=name,size=len(old),sha256=h))
            replacement=overlay/name
            if not replacement.is_file():continue
            new=replacement.read_bytes()
            if new==old:continue
            entry=packed[name];assert new==disc.read(entry['offset'],entry['size']),name
            delta=bytearray(new)
            for i in range(min(len(old),len(new))):delta[i]^=old[i]
            compressed=zlib.compress(delta,9);delta_name=f'deltas/{len(patches):03d}.xor.z';z.writestr(delta_name,compressed)
            patches.append(dict(path=name,original_sha256=h,patched_sha256=hashlib.sha256(new).hexdigest(),patched_size=len(new),delta=delta_name,delta_bytes=len(compressed)))
        manifest=dict(file_count=len(rows),directories=dirs,files=rows)
        assert len(rows)==1451 and set(packed)=={r['path'] for r in rows}
        _,nodes,target_size=layout(manifest,{r['path']:r for r in patches});assert target_size==reference.stat().st_size
        packed_all={e['path']:e for e in disc.entries}
        for n in nodes:
            if n['directory']:
                if not n['path']:offset=34*2048
                else:offset=packed_all[n['path']]['offset']
                assert bytes(n['table'])==disc.read(offset,n['size']),n['path']
        metadata=dict(version='v0.851',source_files=manifest,patches=patches,target_size=target_size,target_sha256=build['sha256'],patch_format='zlib-compressed XOR; original required',game_images_included=False)
        z.writestr('manifest.json',json.dumps(metadata,ensure_ascii=False,separators=(',',':')))
    disc.close()
    proof=dict(version='v0.851',source_size=raw.stat().st_size,source_sha256=sha(raw),target_size=target_size,target_sha256=build['sha256'],source_files=1451,patch_files=len(patches),patch_bundle_size=output.stat().st_size,patch_bundle_sha256=sha(output),game_images_included=False)
    (root/'docs/verification/patch-data.json').write_text(json.dumps(proof,indent=2)+'\n',encoding='utf8')
    print(json.dumps(proof,indent=2))

if __name__=='__main__':main()
