"""Generate v1.1 documentation and checksums from verified release bytes."""
import argparse,hashlib,json,shutil,sys,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REPO='https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr'
TAG='v1.1'


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf8'))
def write(p,s):p.write_text(s,encoding='utf8')
def public(value):
    if isinstance(value,dict):return {k:public(v) for k,v in value.items() if k not in ('iso_path','path','source_iso','iso')}
    if isinstance(value,list):return [public(v) for v in value]
    return '<local-workspace>' if isinstance(value,str) and (value.startswith('C:') or value.startswith('/sdcard/')) else value


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--project',required=True,type=Path);a=ap.parse_args();work=a.project.resolve()
    delta=read(ROOT/'docs/verification/patch-data.json');test=read(ROOT/'docs/verification/patcher-exe.json')
    assert delta['version']==test['version']==TAG and test['passed']
    release=work/'analysis/release-v1.1';image=read(release/'release-image.json');assert image['iso_sha256']==delta['target_sha256']
    runtime=work/'analysis/retail-memory-20261211'
    sources={
        'retail-data-v11.json':release/'data-audit.json',
        'release-image-v11.json':release/'release-image.json',
        'native-kernel-v11.json':release/'pc/native-runtime.json',
        'font-codec-v11.json':runtime/'font-verification.json',
        'lyric-paging-v11.json':runtime/'song-verification.json',
        'frontend-v11.json':runtime/'frontend-verification.json',
        'modern-controls-v11.json':runtime/'controls-tests/verification.json',
        'credits-vocal-v11.json':release/'credits-vocal-review.json',
        'save-ui-v11.json':work/'analysis/save-time-fix/report.json',
    }
    for name,path in sources.items():
        report=read(path);assert report['passed'];report=public(report)
        report.pop('local_only',None);report.pop('github_uploaded',None)
        if name=='retail-data-v11.json':
            report['basis_r8_iso_sha256']=report.pop('iso_sha256')
            report['release_iso_sha256']=delta['target_sha256']
            report['release_all_game_files_match_basis']=True
        if name=='save-ui-v11.json':report['note']='Earlier native UI fixtures; all repaired code and glyphs preserved in v1.1 by scope comparison.'
        write(ROOT/'docs/verification'/name,json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    pc=read(release/'pc/native-runtime.json');assert pc['iso_sha256']==delta['target_sha256'] and pc['normal_process_shutdown']
    counts={}
    for c in read(work/'analysis/translation-review-third/corrections.json')['changes']:counts[c['scope']]=counts.get(c['scope'],0)+1
    assert sum(counts.values())==253
    write(ROOT/'docs/verification/proofreading-v11.json',json.dumps(dict(passed=True,corrections=253,by_scope=counts,preserved_in_r8_and_v11=True),ensure_ascii=False,indent=2)+'\n')
    screens=ROOT/'docs/screenshots'
    for src,dst in [(release/'credit-song-panel.png','ending-vocals-v11.png'),
        (work/'analysis/credits-localization/page-61-final-iso.png','ending-localization-v11.png'),
        (work/'analysis/modern-controls/pc-final-multi-lock.png','modern-target-lock.png'),
        (work/'analysis/modern-controls/pc-encounter-off.png','modern-encounter-off.png')]:shutil.copyfile(src,screens/dst)
    for name in ('retail_font.c','retail_song_io.h','modern_controls.c','modern_controls_geometry.h','modern_controls_camera.h','modern_controls_toast.h'):
        target=ROOT/'runtime'/name;target.parent.mkdir(exist_ok=True);shutil.copyfile(work/'tools'/name,target)
    for name in ('puff.c','puff.h','retail_setjmp.h'):
        target=ROOT/'runtime/retail_codec'/name;target.parent.mkdir(exist_ok=True);shutil.copyfile(work/'tools/retail_codec'/name,target)
    shutil.copyfile(work/'analysis/modern-controls/modern_controls_config.h',ROOT/'runtime/modern_controls_config.h')
    shutil.copyfile(work/'config/modern-controls.json',ROOT/'runtime/modern-controls.json')
    write(ROOT/'licenses/puff.txt',(work/'output/modern-controls/r8-retail-memory/LICENSE-puff.txt').read_text(encoding='utf8').rstrip()+'\n')
    write(ROOT/'runtime/README.md','''# 게임 패치 런타임 참고 소스

v1.1에 포함된 현대식 조작·폰트 캐시·자막 읽기 코드입니다. 폰트 데이터,
자막 비트맵과 생성 헤더는 차분 묶음에 들어 있습니다. 이 폴더만으로 전체
게임을 빌드하는 구성은 아니며 게임 원본과 기존 한국어화 작업 폴더가 필요합니다.
배포 패처의 빌드와 게임 리소스의 재생성은 별개입니다.

puff 2.3: Copyright (C) 2002-2013 Mark Adler. 라이선스는
retail_codec/puff.h와 ../licenses/puff.txt에 보존했습니다. 프리스탠딩 x86용
setjmp 헤더 변경은 수정된 puff.c에 표시되어 있습니다.
''')
    name='Rent-A-Hero-No1-Kr-patch-data-v1.1.zip';shutil.copyfile(ROOT/'patcher/patch-data.zip',ROOT/'dist'/name)
    names=['Rent-A-Hero-No1-Kr-Patcher-v1.1.exe',name,'hakuX-Integrated-QA2-RentHero-20261202.apk','hakuX-Integrated-QA2-RentHero-source-20261202.zip']
    records=[dict(file=n,size=(ROOT/'dist'/n).stat().st_size,sha256=sha(ROOT/'dist'/n)) for n in names]
    apk=read(ROOT/'docs/verification/apk.json')
    assert records[0]['sha256']==test['executable_sha256']
    assert records[1]['sha256']==test['patch_bundle_sha256']==delta['patch_bundle_sha256']
    assert records[2]['sha256']==apk['apk_sha256'] and records[3]['sha256']==apk['source_sha256']
    write(ROOT/'docs/verification/release-assets.json',json.dumps(dict(version=TAG,assets=records),indent=2)+'\n')
    sys.path.insert(0,str(ROOT/'patcher'))
    from engine import layout
    with zipfile.ZipFile(ROOT/'patcher/patch-data.zip') as z:manifest=json.loads(z.read('manifest.json'))
    compact_size=layout(manifest['source_files'],{})[2]
    compact=next(r for r in test['runs'] if r['input_kind']=='compact-xiso')
    original_name=Path(read(work/'analysis/disc_manifest.json')['source']).name
    roms=[dict(role='패치 전 · 일본판 원본 전체 ISO',file=original_name,size=delta['source_size'],sha256=delta['source_sha256']),
        dict(role='패치 전 · 검증용 일본판 compact XISO',file='original-compact.xiso.iso',size=compact_size,sha256=compact['source_sha256']),
        dict(role='패치 후 · v1.1 한국어 XISO',file='Rent-A-Hero-No1-KO-v1.1.xiso.iso',size=delta['target_size'],sha256=delta['target_sha256'])]
    rom_table='| 구분 | 크기(bytes) | SHA-256 |\n| --- | ---: | --- |\n'+'\n'.join(f"| {r['role']} | {r['size']:,} | `{r['sha256']}` |" for r in roms)
    write(ROOT/'docs/verification/rom-hashes-v11.json',json.dumps(dict(version=TAG,roms=roms,original_images_not_distributed=True),ensure_ascii=False,indent=2)+'\n')
    sums=''.join(f"{r['sha256']}  {r['file']}\n" for r in records)
    sums+='\n# ROM hashes before/after patching; ROM images are NOT included.\n'+''.join(f"{r['sha256']}  {r['file']}\n" for r in roms)
    write(ROOT/'SHA256SUMS.txt',sums);write(ROOT/'dist/SHA256SUMS.txt',sums)
    rows='\n'.join(f"| [{r['file']}]({REPO}/releases/download/{TAG}/{r['file']}) | {r['size']:,} | `{r['sha256']}` |" for r in records)
    hashes=f'''# 비공식 한글패치 v1.1 SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
{rows}

## 롬 패치 전·후 SHA-256

{rom_table}

compact 원본은 내부 파일 1,451개의 경로·크기·SHA-256으로 확인합니다.
이미 한글화된 이미지에는 적용하지 않습니다. 컨테이너 모양이 달라도 지원하는
일본판 원본이면 패치 결과 전체 해시는 위 값과 같습니다. 표의 compact 해시는
검증에 사용한 배치의 값이며, 같은 원본 파일을 다른 배치로 묶으면 전체 해시는
달라질 수 있습니다. 파일명을 바꿔도 파일의 SHA-256 값은 바뀌지 않습니다.

검증에 사용한 r8의 전체 ISO 해시는 `{image['end_tested_r8_iso_sha256']}`입니다.
v1.1은 그 이미지의 게임 파일 1,452개를 그대로 보존하고, 파일 사이 미사용
영역의 구형 실행파일 잔재만 0으로 정리했으므로 전체 ISO 해시는 달라집니다.
실행 파일·글리프·시나리오·음원·영상·모델 데이터는 r8과 같습니다.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\\Rent-A-Hero-No1-Kr-Patcher-v1.1.exe'
```
'''
    write(ROOT/'docs/HASHES.md',hashes)
    controls='''| 입력 | 동작 |
| --- | --- |
| 왼쪽 스틱 | 필드 360도 이동. 스토리 전투·배틀 모드에서는 원작 십자키와 같은 8방향 이동 |
| L3 한 번 | 대시 시작. 버튼을 놓아도 유지하고, 스틱을 중립으로 놓으면 해제 |
| 오른쪽 스틱 | 원작 구도를 기준으로 카메라 회전. 상하·좌우 반전 적용 |
| 전투 중 R3 | 가까운 적 고정 / 다시 누르면 해제 |
| 고정 중 오른쪽 스틱 좌우 | 다음 적 선택. 중립으로 되돌린 뒤 다시 기울이면 다음 선택 |
| LB / Xbox 흰색(White) 버튼 | 랜덤 인카운트 켜기·끄기. 한글 알림을 잠시 표시 |
'''
    changes='''## v0.88 이후 수정·추가 내용

### 이동·대시·타겟 고정

- 왼쪽 스틱 이동을 필드와 전투에 연결했습니다. 스토리 전투 진입 후 아날로그가 막히던 상태 판정을 수정했습니다.
- L3 대시는 한 번 누르면 시작하고 스틱을 놓으면 해제됩니다. 기존 십자키도 사용할 수 있습니다.
- R3로 적을 고정하고 오른쪽 스틱 좌우로 대상을 전환합니다. 적 몸통에 청록색 표식이 표시되며, 처치되거나 유효한 대상이 없어지면 해제됩니다. 화면 밖·벽 뒤의 표식은 숨깁니다.
- 고정 중 공격은 대상 방향으로 몸을 돌리는 방식입니다. 원작의 사거리·타격 판정·공격 이동량을 유지합니다. 달리는 중 A 일반 공격을 하면 대상 쪽으로 순간이동하던 오류를 수정했습니다. 회전 시 애니메이션 기준점도 원작 방식으로 보정합니다.
- 노바의 특정 장면에서 일시정지 금지 상태를 이동 금지로 잘못 읽던 조건을 수정했습니다. 대화·실제 일시정지·장면 전환·전투 연출의 조작 제한은 유지합니다.

### 원작 구도를 유지하는 카메라

- 오른쪽 스틱으로 상하·좌우를 조절하며 양축 반전을 적용했습니다. 원작이 계산한 주시점·높이·거리와 시야각을 기준으로 회전을 더합니다.
- 달리기 애니메이션의 몸 높이를 따라가며 화면이 위아래로 흔들리던 동작을 제거했습니다. 시점 이동과 회전에 완충·속도 제한을 적용했습니다.
- 실내의 천장 판정으로 카메라가 지나치게 가까워지던 동작과 일정 거리에서 원래 시점으로 갑자기 돌아가던 동작을 수정했습니다. 벽에 걸리면 추가 회전을 제한합니다.
- 기본 스틱 데드존은 20%, 좌우 회전은 초당 55도·상하 회전은 초당 25도입니다. 실내 회전은 좌우 ±50도·상하 ±4도, 실외 상하는 ±8도 범위입니다.
- 락온 대상이 바뀌어도 카메라를 적 뒤로 즉시 옮기지 않습니다.

### 랜덤 인카운트 전환

- LB(원래 Xbox의 흰색 버튼)로 켜짐·꺼짐을 전환하고 인게임 한글 알림을 표시합니다.
- 스토리에서 직접 시작하는 전투는 유지하며 랜덤 전투 추첨만 제어합니다. 설정은 장면 이동 중 유지되고, 게임을 새로 실행하면 켜짐으로 시작합니다. 세이브 형식에는 설정을 추가하지 않았습니다.

### 번역·저장 화면·숫자 표시

- 원문 해석·어투·문법·띄어쓰기·고유명사를 재검수해 시나리오 216건, 실행파일 문구 30건, 메일 7건 등 253건을 교정했습니다. 기존 이름·아이템 조사 처리를 유지합니다.
- 저장 2번 칸의 `09:06:27`에서 마지막 `7`이 다음 칸으로 넘어가던 글자 캐시 배치를 수정했습니다. 원래 숫자·콜론의 위치와 픽셀, 저장 데이터 형식을 유지합니다.
- 능력치 분배 화면에서 숫자 4의 옆과 6·7 등의 아래에 남던 잔상을 제거했습니다. 0~9 전체와 텍스처 필터 경계를 확인했으며 다른 화면의 글꼴 모양·크기를 바꾸지 않았습니다.
- 기존 `틈` 받침·`이`의 세로획 누락 방지, 선택지·기부 탭·고드 표시·넘김 화살표의 잔상 수정과 주요 UI 한글화를 유지합니다.

### 64MB 메모리와 디스크 데이터

- 다하네 이동 시 메모리가 부족해 종료되던 문제에 대응해 ROM 상주 메모리를 **1,696KiB 절감**했습니다. 에뮬레이터의 RAM을 128MB로 늘리는 방식은 사용하지 않았습니다.
- 한글 11,223자를 작은 블록으로 무손실 압축하고 256자 고정 캐시에서 복원합니다. 폰트를 다시 그리거나 굵게 바꾸지 않았고 모든 글리프 픽셀을 대조했습니다.
- 노래 자막 43장의 RLE 데이터는 `KR_SONG.BIN`에서 필요할 때만 읽습니다. Xbox 커널의 읽기 전용·동기식 API와 고정 버퍼를 사용합니다. 파일이 없거나 잘리면 자막을 생략하고 게임 렌더링 상태를 복구합니다.
- 사용하지 않는 런타임 예약 공간을 줄였습니다. 기존 시나리오·그림·모델·음원·영상·저장 형식은 유지합니다.
- 정식 배포 ISO는 엔딩을 확인한 r8의 게임 파일 1,452개와 같습니다. 파일 사이 미사용 구간 1,739,036바이트에서 이전 실행파일의 비영(非零) 데이터 602,754바이트를 0으로 정리했습니다. 이 때문에 r8과 전체 ISO 해시만 다릅니다.

### 엔딩 크레딧

- 마지막 제작진 카드의 빈 공간에 `한글화` / `기타 깎는 노인`을 추가했습니다. 기존 스태프 글자·사진을 보존하고 가사 영역과 겹치지 않도록 배치했습니다.
- 주제가 보컬은 **카게야마 히로노부**, 도움은 **미츠요시 타케노부**로 표기되어 있습니다. 앞쪽의 `카리스만 싱어: 미츠요시 타케노부`는 원작에 있는 별도 항목이므로 유지했습니다.
- [공식 사운드트랙 소개](https://www.marv.jp/titles/mc/912/)와 원본 엔딩 표기를 대조했습니다. 이 보컬 이름은 이미 올바르게 들어 있어 변경하지 않았습니다.
'''
    validation='''## 검증한 범위

- 사용자가 노바에서 r8로 **엔딩까지 플레이 완료**했다고 확인했습니다. v1.1의 실제 게임 파일은 그 r8과 전부 같습니다.
- 일본판 원본 전체 ISO와 compact XISO를 배포 EXE로 각각 패치해 동일한 최종 SHA-256을 확인했습니다. 원본 보존·덮어쓰기 거부·잘못된 입력과 손상된 XBE 거부·취소·배치 겹침/범위 초과 거부도 검사했습니다.
- 실행파일 섹션 18개의 검증값, 가상주소 범위·타이틀 ID·지역/매체 설정·TLS·스택/힙 설정·저장 코드 보존을 확인했습니다. 디스크 파일 1,452개의 범위·겹침·이름 길이와 추가 자막 데이터의 모든 프레임을 검사했습니다.
- 64MB 조건에서 Xbox BIOS·실제 Xbox 커널을 사용하는 PC 에뮬레이터로 최종 ISO를 새로 부팅했습니다. 로드된 런타임 코드·압축 데이터 658,888바이트와 연결 지점, NtOpenFile/NtReadFile/NtClose의 커널 연결을 대조했습니다. 검사에는 HDD·EEPROM 복사본을 사용했고 원본 해시를 보존했습니다.
- 컴파일된 x86 코드로 글리프·경계·캐시 검사 15,409건, 이동·전투·카메라 검사 268건, 실제 메뉴 호출 22건과 자막 43장의 픽셀을 확인했습니다. 저장 UI의 기존 96개 배치·272개 숫자 그리기·2,560개 필터 검사를 유지하는 코드도 보존했습니다.

**Xbox 본체에서 직접 실행한 검증은 아직 없습니다.** 위 검사는 실기와 관련된 데이터·64MB 조건 및 네이티브 커널 호환 검증이며 모든 본체·BIOS 조합의 동작을 보증하는 의미는 아닙니다.

일부 배경·소품·보존 지정 이미지의 일본어와 사용 여부가 확인되지 않은 구형 문구는 원문을 유지합니다. 영상 내부 문구 전체를 다시 그리는 작업도 보류 상태입니다. 주제곡 가사 자막은 포함되어 있습니다.
'''
    install=f'''## 패치 방법

1. 보유한 **Xbox 일본판 원본 ISO 또는 같은 내용의 compact XISO**를 준비합니다. 기존 한글판에 덧씌우지 않습니다.
2. Windows에서 `Rent-A-Hero-No1-Kr-Patcher-v1.1.exe`를 실행합니다. Python 설치와 별도 차분 다운로드는 필요 없습니다.
3. 원본과 새 저장 위치를 선택하고 **한국어 패치 시작**을 누릅니다. 여유 공간은 3GB 이상 확보하세요.
4. 패처가 원본 1,451개 파일을 검사하고 114개 파일의 차분과 자막 데이터 1개를 적용한 뒤 최종 해시를 검사합니다. 원본·기존 출력 파일은 덮어쓰지 않습니다.
5. 완성된 `Rent-A-Hero-No1-KO-v1.1.xiso.iso`를 실행합니다. 결과 크기는 **{delta['target_size']:,} bytes**입니다.

**새 이미지로 완전히 다시 부팅한 뒤 게임 내 일반 저장을 불러오세요.** 기존 에뮬레이터 강제저장은 이전 실행 코드와 메모리 배치까지 복원합니다. 일반 게임 세이브의 타이틀 ID·형식은 유지합니다.

Android에서는 첨부한 기존 QA2 APK를 사용합니다. 같은 APK가 설치되어 있다면 재설치할 필요가 없습니다. LB가 흰색(White), L3/R3가 스틱 버튼으로 연결되어 있어야 합니다.
Xbox 본체에서는 개조 게임을 실행할 수 있는 환경이 필요합니다. 게임 폴더로 실행할 경우 파일을 전부 복사하고 **KR_SONG.BIN을 DEFAULT.XBE와 같은 폴더에 포함**하세요.
'''
    downloads='''## 다운로드 파일

| 파일 | 용도 |
| --- | --- |
| `Rent-A-Hero-No1-Kr-Patcher-v1.1.exe` | 차분이 내장된 Windows 독립 실행 패처 |
| `Rent-A-Hero-No1-Kr-patch-data-v1.1.zip` | 소스 실행·패처 재빌드용 차분. EXE 사용자는 별도 다운로드 불필요 |
| `hakuX-Integrated-QA2-RentHero-20261202.apk` | DVD 인증 종료 문제를 수정한 기존 Android ARM64용 비공식 APK |
| `hakuX-Integrated-QA2-RentHero-source-20261202.zip` | APK 전체 대응 소스·의존성·빌드 절차·라이선스 |
| `SHA256SUMS.txt` | 위 배포 파일 4개의 SHA-256 |

게임 패치 버전 v1.1과 APK 버전 `1.3.0-integrated-qa2-rentfix`는 별개입니다. APK와 대응 소스는 이전 공개판과 같은 바이트입니다. 원본 게임 ISO·BIOS·사용자 세이브·서명 개인 키는 배포하지 않습니다.
'''
    overview='''시나리오·게임 문구·메일·주요 메뉴와 타이틀을 한국어화하고, 한글 자모 조합 이름 입력과 노래 가사 자막을 지원합니다. 원작의 글자 크기·굵기를 유지하며 반각 공백과 대사창 줄바꿈을 적용합니다. v1.1에는 현대식 스틱 조작, 카메라 개선, 적 고정, 인카운트 전환과 64MB 메모리 수정이 포함됩니다.

기존 시나리오 고유 문구 7,057개, 실행파일 문구 2,244개, 메일 184통/3,835행의 한국어화와 폭탄 해제·SECA OS·아이템 박스·상점 메뉴 수정을 이어받습니다. 한자 입력 탭 대신 최대 8글자의 한글 조합 이름을 만들 수 있습니다.
'''
    gallery='''## 화면

이름 입력·대사·메뉴·가사는 기존 실제 실행 화면입니다. 타겟 고정과 인카운트 화면은 현대식 조작 개발 중 실제 PC 실행에서 얻었으며 관련 표시·동작은 v1.1에도 유지됩니다. 아래 주제가 표기는 최종 ISO의 텍스처를 직접 디코딩한 확인 이미지입니다.

| 한글 이름 입력 | 한국어 대사 |
| --- | --- |
| ![한글 이름 입력](docs/screenshots/name-entry.png) | ![한국어 대사](docs/screenshots/dialogue.png) |

| 적 고정 | 랜덤 인카운트 전환 |
| --- | --- |
| ![청록색 타겟 표시](docs/screenshots/modern-target-lock.png) | ![인카운트 꺼짐 알림](docs/screenshots/modern-encounter-off.png) |

| 메일 | 저장·불러오기 |
| --- | --- |
| ![메일](docs/screenshots/seca-mail.png) | ![저장·불러오기](docs/screenshots/seca-save-load.png) |

![폭탄 해제 안내](docs/screenshots/bomb-intro-v088.png)
![하단 가사](docs/screenshots/song-bottom.png)
![엔딩 주제가 보컬 표기 — ISO 디코딩](docs/screenshots/ending-vocals-v11.png)
![엔딩 한글화 표기 — ISO 디코딩](docs/screenshots/ending-localization-v11.png)
'''
    build='''## 패처 소스 실행·빌드

Python 3.10 이상에서 릴리스의 차분 ZIP을 **압축 해제하지 않고** `patcher/patch-data.zip`으로 저장합니다.

```powershell
python patcher/patcher.py
python -m pip install -r requirements-build.txt
powershell -ExecutionPolicy Bypass -File tools/build_patcher.ps1
```

차분 재생성에는 일본판 원본과 검증된 한국어화 작업 폴더가 필요합니다.
`python tools/build_patch_data_v11.py --project 작업폴더`로 만들 수 있습니다.
`tools/verify_release_patcher.py --source 원본.iso`는 EXE 결과와 오류 처리를 검사합니다.
게임 런타임 참고 소스는 `runtime/`, APK 빌드는 대응 소스 ZIP의 `BUILD.txt`를 참고하세요.

원작: SEGA. 이 프로젝트는 SEGA와 무관한 비공식 패치입니다.
한글화: **기타 깎는 노인**. 글꼴·패처·압축 해제기·APK 라이선스는 [THIRD_PARTY.md](THIRD_PARTY.md)를 참고하세요.
'''
    readme=f'''![렌타 히어로 No.1 한국어 타이틀](docs/screenshots/title.png)

# XBOX-Rent-A-Hero-No1-Kr

**렌타 히어로 No.1 — 비공식 한글패치 v1.1 정식버전**

**[v1.1 다운로드]({REPO}/releases/tag/v1.1) · [상세 변경 내역](docs/CHANGES-v1.1.md) · [해시](docs/HASHES.md) · [개조 APK](emulator/README-KO.md)**

{overview}
{downloads}
{install}
## 롬 패치 전·후 SHA-256

{rom_table}

compact 원본의 전체 해시는 디스크 배치에 따라 달라질 수 있습니다. 표의 값은 EXE 검증에 사용한 이미지 기준입니다. 원본 게임 이미지는 배포하지 않습니다.

## 조작

{controls}
{changes}
{gallery}
{validation}
패치 결과 SHA-256: `{delta['target_sha256']}`

[배포 EXE·차분·APK·대응 소스 전체 해시](docs/HASHES.md) · [검증 기록](docs/verification/)

{build}'''
    write(ROOT/'README.md',readme)
    write(ROOT/'docs/CHANGES-v1.1.md','# 비공식 한글패치 v1.1 정식버전 상세 변경 내역\n\n'+changes+'\n## 조작표\n\n'+controls+'\n'+validation)
    notes=f'''![한국어 타이틀]({REPO}/raw/v1.1/docs/screenshots/title.png)

# 렌타 히어로 No.1 — 비공식 한글패치 v1.1 정식버전

{overview}
{changes}
## 조작

{controls}
{downloads}
{install}
{validation}
## 화면

![적 고정]({REPO}/raw/v1.1/docs/screenshots/modern-target-lock.png)
![인카운트 전환]({REPO}/raw/v1.1/docs/screenshots/modern-encounter-off.png)
![한글 이름 입력]({REPO}/raw/v1.1/docs/screenshots/name-entry.png)
![한국어 대사]({REPO}/raw/v1.1/docs/screenshots/dialogue.png)
![엔딩 보컬 표기 — ISO 디코딩]({REPO}/raw/v1.1/docs/screenshots/ending-vocals-v11.png)

[전체 화면·설치 설명]({REPO}/tree/v1.1) · [APK 설명]({REPO}/blob/v1.1/emulator/README-KO.md)

## SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
{rows}

### 롬 패치 전·후 SHA-256

{rom_table}

compact 원본의 전체 해시는 디스크 배치에 따라 달라질 수 있습니다. 표의 값은 EXE 검증에 사용한 이미지 기준입니다. 원본 게임 이미지는 배포하지 않습니다.

패치 결과 XISO: **{delta['target_size']:,} bytes**

`{delta['target_sha256']}`

[원본·전체 해시 목록]({REPO}/blob/v1.1/docs/HASHES.md)

한글화: **기타 깎는 노인**. SEGA와 무관한 비공식 패치이며 원본 게임 이미지는 포함하지 않습니다.
'''
    write(ROOT/'docs/RELEASE-v1.1.md',notes)
    third=ROOT/'THIRD_PARTY.md';text=third.read_text(encoding='utf8')
    if 'puff 2.3' not in text:write(third,text+'\n- 게임 내 폰트 압축 해제에 Mark Adler의 puff 2.3을 사용합니다. 원본 라이선스는 [licenses/puff.txt](licenses/puff.txt), 수정 표시를 포함한 소스는 `runtime/retail_codec/`에 있습니다.\n')
    emu=ROOT/'emulator/README-KO.md';text=emu.read_text(encoding='utf8').replace('게임 패치 버전은 v0.88','게임 패치 버전은 v1.1').replace('v0.85 릴리스에서 APK','현재 v1.1 릴리스에서 APK').replace('Rent-A-Hero-No1-KO-v0.85.xiso.iso','Rent-A-Hero-No1-KO-v1.1.xiso.iso')
    old='- v0.85의 최신 UI·글리프 수정은 PC에서 확인했습니다. 이번 게시 과정에서 Android 기기를 다시 연결한 검증과 전체 게임 완주는 수행하지 않았습니다.'
    text=text.replace(old,'- v1.1의 기반 r8을 사용자가 노바에서 엔딩까지 플레이했다고 확인했습니다. APK 자체는 같은 QA2이며 배포 바이트가 이전 서명 검증본과 일치하는 것을 다시 확인했습니다. Xbox 본체 직접 검증은 수행하지 않았습니다.')
    write(emu,text)
    print('v1.1 docs,4 asset hashes,9 runtime reports and screenshots prepared',flush=True)


if __name__=='__main__':main()
