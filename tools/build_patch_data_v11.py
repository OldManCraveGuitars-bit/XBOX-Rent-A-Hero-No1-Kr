"""Build original-dependent v1.1 deltas with the exact end-tested disc layout."""
import argparse,hashlib,json,sys,zipfile,zlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'patcher'))
from engine import Disc,layout


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--project',required=True,type=Path);a=ap.parse_args();work=a.project.resolve()
    audit=json.loads((work/'analysis/release-v1.1/data-audit.json').read_text());assert audit['passed']
    image=json.loads((work/'analysis/release-v1.1/release-image.json').read_text())
    assert image['passed'] and image['all_1452_game_files_byte_exact_to_end_tested_r8']
    reference=Path(image['iso_path']);assert sha(reference)==image['iso_sha256']
    source=Path(json.loads((work/'analysis/disc_manifest.json').read_text())['source'])
    original=Disc(source);disc=Disc(reference)
    rows=[];patches=[];additions=[]
    target={e['path']:e for e in disc.entries};files={e['path']:e for e in original.entries if not e['directory']}
    assert len(files)==1451
    dirs=[e['path'] for e in original.entries if e['directory']]
    result_path=ROOT/'patcher/patch-data.zip'
    with zipfile.ZipFile(result_path,'w',zipfile.ZIP_DEFLATED,9) as z:
        z.writestr('descriptor.bin',disc.read(disc.base+0x10000,2048))
        for name,e in sorted(files.items()):
            old=original.read(e['offset'],e['size']);h=hashlib.sha256(old).hexdigest()
            rows.append(dict(path=name,size=len(old),sha256=h))
            t=target[name];new=disc.read(t['offset'],t['size'])
            if old==new:continue
            delta=bytearray(new)
            for i in range(min(len(old),len(new))):delta[i]^=old[i]
            compressed=zlib.compress(delta,9);delta_name=f'deltas/{len(patches):03d}.xor.z';z.writestr(delta_name,compressed)
            patches.append(dict(path=name,original_sha256=h,patched_sha256=hashlib.sha256(new).hexdigest(),patched_size=len(new),delta=delta_name,delta_bytes=len(compressed)))
        for name,e in sorted(target.items()):
            if name in files or e['directory']:continue
            assert name=='KR_SONG.BIN';data=disc.read(e['offset'],e['size']);key='additions/KR_SONG.BIN'
            z.writestr(key,data);additions.append(dict(path=name,size=len(data),sha256=hashlib.sha256(data).hexdigest(),data=key))
        manifest=dict(file_count=len(rows),directories=dirs,files=rows)
        root_sector,root_size=__import__('struct').unpack_from('<II',disc.read(disc.base+0x10000,2048),20)
        fixed=[dict(path='',directory=True,sector=root_sector,size=root_size)]+[
            dict(path=e['path'],directory=e['directory'],sector=(e['offset']-disc.base)//2048,size=e['size']) for e in disc.entries]
        _,nodes,size=layout(manifest,{r['path']:r for r in patches},additions,fixed,reference.stat().st_size)
        for n in nodes:
            if n['directory']:assert bytes(n['table'])==disc.read(n['sector']*2048,n['size']),n['path']
        metadata=dict(version='v1.1',format_version=2,source_files=manifest,patches=patches,additions=additions,
            target_layout=fixed,target_size=size,target_sha256=image['iso_sha256'],
            patch_format='original-dependent zlib XOR; fixed verified XDVDFS layout; added lyric RLE',game_images_included=False)
        z.writestr('manifest.json',json.dumps(metadata,ensure_ascii=False,separators=(',',':')))
    original.close();disc.close()
    proof=dict(version='v1.1',source_size=source.stat().st_size,source_sha256=sha(source),target_size=size,
        target_sha256=image['iso_sha256'],source_files=1451,patch_files=len(patches),added_files=len(additions),
        target_files=1452,patch_bundle_size=result_path.stat().st_size,patch_bundle_sha256=sha(result_path),
        all_game_files_equal_end_tested_r8=True,padding_only_cleanup=True,game_images_included=False)
    (ROOT/'docs/verification/patch-data.json').write_text(json.dumps(proof,indent=2)+'\n',encoding='utf8')
    print(json.dumps(proof,indent=2),flush=True)


if __name__=='__main__':main()
