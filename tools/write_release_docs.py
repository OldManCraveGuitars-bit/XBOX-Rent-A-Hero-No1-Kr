"""Write the v0.861 README, release notes and SHA-256 lists from shipped bytes."""
from pathlib import Path
import hashlib,json,shutil

ROOT=Path(__file__).resolve().parents[1]
REPO='https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr'
TAG='v0.861'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
    delta=json.loads((ROOT/'docs/verification/patch-data.json').read_text(encoding='utf8'))
    verification=json.loads((ROOT/'docs/verification/patcher-exe.json').read_text(encoding='utf8'));assert verification['passed'] and verification['version']==TAG
    apk=json.loads((ROOT/'docs/verification/apk.json').read_text(encoding='utf8'))
    name='Rent-A-Hero-No1-Kr-patch-data-v0.861.zip';shutil.copy2(ROOT/'patcher/patch-data.zip',ROOT/'dist'/name)
    assets=['Rent-A-Hero-No1-Kr-Patcher-v0.861.exe',name,'hakuX-Integrated-QA2-RentHero-20261202.apk','hakuX-Integrated-QA2-RentHero-source-20261202.zip']
    records=[dict(file=n,size=(ROOT/'dist'/n).stat().st_size,sha256=sha(ROOT/'dist'/n)) for n in assets]
    assert records[0]['sha256']==verification['executable_sha256'] and records[1]['sha256']==verification['patch_bundle_sha256']
    assert records[1]['sha256']==delta['patch_bundle_sha256'] and records[2]['sha256']==apk['apk_sha256'] and records[3]['sha256']==apk['source_sha256']
    checksums=''.join(f'{r["sha256"]}  {r["file"]}\n' for r in records)
    (ROOT/'dist/SHA256SUMS.txt').write_text(checksums,encoding='utf8');(ROOT/'SHA256SUMS.txt').write_text(checksums,encoding='utf8')
    rows='\n'.join(f'| [{r["file"]}]({REPO}/releases/download/{TAG}/{r["file"]}) | {r["size"]:,} | `{r["sha256"]}` |' for r in records)
    original=(f'| 일본판 원본 전체 ISO | {delta["source_size"]:,} | `{delta["source_sha256"]}` |\n'
              f'| v0.861 패치 결과 XISO | {delta["target_size"]:,} | `{delta["target_sha256"]}` |')
    compact=next(r for r in verification['runs'] if r['input_kind']=='compact-xiso')
    hashes=f'''# v0.861 SHA-256

파일 이름 변경은 해시에 영향을 주지 않습니다. `SHA256SUMS.txt`는 릴리스에 첨부한4개 파일의 실제 바이트에서 계산했습니다.

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
{rows}

| 게임 이미지 — 원본은 직접 준비 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
{original}

검증용으로 재구성한 일본판 compact XISO의 SHA-256은 `{compact['source_sha256']}`입니다. compact 이미지의 컨테이너 레이아웃에 따라 전체 해시는 달라질 수 있으며, 패처는 내부1451파일의 경로·크기·SHA-256으로 원본을 확인합니다. 이미 한글 패치를 적용한 이미지는 입력으로 사용하지 않습니다.

APK 내부 `libhakuxcore.so`: `{apk['core_sha256']}`.

Windows PowerShell에서 확인:

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\\Rent-A-Hero-No1-Kr-Patcher-v0.861.exe'
```
'''
    (ROOT/'docs/HASHES.md').write_text(hashes,encoding='utf8')
    readme=f'''![렌타 히어로 No.1 한국어 타이틀](docs/screenshots/title.png)

# XBOX-Rent-A-Hero-No1-Kr

**렌타 히어로 No.1 · Xbox 일본판 한국어 패치 v0.861**

시나리오·게임 내 문구·주요 메뉴와 타이틀을 한국어로 바꿉니다. 한글 자모 조합 이름 입력과 노래 가사 자막을 지원합니다. 원작의 글자 크기와 분위기를 살리고, 공백은 반각을 사용합니다.

**[v0.861 다운로드]({REPO}/releases/tag/{TAG}) · [개조 hakuX APK 설명](emulator/README-KO.md) · [전체 해시 목록](docs/HASHES.md)**

## 다운로드 파일

| 파일 | 용도 |
| --- | --- |
| `Rent-A-Hero-No1-Kr-Patcher-v0.861.exe` | Windows용 독립 실행 패처. Python 설치 없이 사용하며 차분 데이터가 내장되어 있습니다. |
| `hakuX-Integrated-QA2-RentHero-20261202.apk` | 렌타 히어로 DVD 인증 종료 문제를 수정한 Android ARM64용 비공식 hakuX. |
| `hakuX-Integrated-QA2-RentHero-source-20261202.zip` | APK의 전체 대응 소스·의존성·라이선스·빌드 절차. |
| `Rent-A-Hero-No1-Kr-patch-data-v0.861.zip` | 소스에서 패처를 실행하거나 재빌드할 때 필요한 차분 묶음. EXE 사용자는 별도로 받을 필요가 없습니다. |
| `SHA256SUMS.txt` | 배포 파일4개의 SHA-256. |

본인이 보유한 **Xbox 일본판 원본 ISO/XISO**를 준비해야 합니다. 원본 게임 이미지·BIOS·사용자 세이브는 배포하지 않습니다.

## 패치 방법

1. Windows에서 `Rent-A-Hero-No1-Kr-Patcher-v0.861.exe`를 실행합니다.
2. 일본판 원본 ISO 또는 같은 파일 구성을 가진 compact XISO를 선택합니다.
3. 새 파일 저장 위치를 정하고 **한국어 패치 시작**을 누릅니다. 출력과 임시 작업에 사용할3GB 이상의 여유 공간을 확보하세요.
4. 패처가 원본 파일1451개를 검사하고{delta["patch_files"]}개 파일에 차분을 적용한 뒤 완성 이미지의 SHA-256까지 확인합니다.
5. 생성한 `Rent-A-Hero-No1-KO-v0.861.xiso.iso`를 Android 기기로 복사해 첨부 hakuX APK에서 실행합니다.

원본은 읽기 전용으로 열며 기존 출력 파일은 덮어쓰지 않습니다. 파일 구성·내용이 다른 판본이나 이전 한글판은 원본 검사에서 중단됩니다. 패치 결과 크기는 **{delta['target_size']:,} bytes**입니다.

## v0.861 수정 — ‘기부’에 겹친 일본어 획 제거

![은행·SECA 상점 수정 전후](docs/screenshots/donate-strokes-v0861.png)

v0.86의 은행과 SECA 상점에서 **기부**의 `부` 위에 원래 일본어 획이 하나씩 남아 겹치는 실수를 수정했습니다. 기존에 바꾼 5문구를 다시 확인했고, 앞서 작업한 SECA OS 20문구도 같은 누락이 없는지 검사했습니다.

- 원래 글자 노드 구성을 독립적으로 읽어 **25문구·6파일·21그룹**의 구성요소를 모두 대조했습니다.
- 은행·SECA 상점의 누락된 획 하나씩만 숨겼습니다. v0.86과 비교하면 디스크 전체에서 **2바이트만 다릅니다.** 실행파일·글꼴·문장·금액 표시·다른1449개 파일은 같습니다.
- 글자 구성을 하나라도 빠뜨리면 빌드가 실패하도록 검사했습니다. 상점의 원래29개 구성요소를 하나씩 누락시킨29개 조건을 모두 거부했습니다.
- PC에서 은행 **예금·인출·기부**, SECA 상점 **기부·대여료**를 다시 확인했습니다. 글꼴·크기·가로세로 비율은 바꾸지 않았습니다.

| SECA 상점 | 은행 |
| --- | --- |
| ![수정한 기부·대여료](docs/screenshots/shop-seca-v0861.png) | ![수정한 예금·인출·기부](docs/screenshots/shop-bank-v0861.png) |

[원인·수정·검증 상세](docs/SHOP-GLYPH-FIX.md) · [v0.86의 금액 여백 수정](docs/SHOP-UI-FIX.md) · [v0.851의 선택지 수정](docs/CHOICE-ATLAS-FIX.md)

일본판 원본에 새 패처를 적용하세요. 게임을 완전히 종료한 뒤 새 이미지로 부팅하고 일반 게임 세이브를 불러오세요. 이전 중간 저장 상태(savestate)는 이전 메뉴 모델을 되살릴 수 있습니다. APK는 이전과 같은 QA2이므로 다시 설치할 필요가 없습니다.

## 기존 한국어화 내용

- 등록한 시나리오 고유 문구7057개, 실행 파일 문구2237개와 개발진·팬 메일184통/3835행을 한국어화했습니다.
- 아이템·기술·의뢰·도움말·운세·저장/불러오기 등 주요 문구와 타이틀·메뉴 글자를 한국어화했습니다.
- 이름 입력의 한자 탭을 한글 자모 조합 입력으로 바꾸고 최대8글자 이름을 지원합니다. 이름·아이템에 붙는 조사도 처리합니다.
- 본문은 Noto Sans KR Regular22를 사용합니다. 반각 공백과 대사창 줄바꿈을 적용하며 문장을 가로로 늘이지 않습니다.
- `틈` 받침과 `이`의 `ㅣ`가 누락되던 공통 글자 캐시 경계 오류를 수정했습니다. 기존 폰트 모양과 굵기는 유지합니다.
- SECA OS의 **메일·종료·업무·저장·불러오기**5문구를 진입·좌우 전환용4벌 자원에 반영했습니다.
- 오프닝·테마곡·엔딩·삽입 영상의 가사43개를 하단 중앙에 표시합니다. 글자 크기·가사 타이밍과 원래 음원은 유지합니다.

## Android용 개조 hakuX

첨부 APK는 **hakuX v1.3.0 기반 Integrated QA2**입니다. 게임 패치 v0.861과 APK 버전 `1.3.0-integrated-qa2-rentfix`는 구분됩니다.

기존 hakuX에서 DVD 인증을5회 재시도한 뒤 게임이 종료되는 문제를 해결하기 위해, 메모리에 로드한 XBE 인증서의 선택적 DVD 검사 플래그1비트만 조정합니다. 디스크의 ISO/XBE에는 쓰지 않습니다. 령2·귀무자·스파이크아웃의 기존 QA 수정도 유지합니다.

패키지는 `com.rfandango.haku_x.integratedqa`이며 공식 앱·QA1과 별도로 설치됩니다. ARM64 Android와 Vulkan 지원 GPU가 필요하고, 기기에 맞는 그래픽 드라이버 설정을 사용해야 합니다. 드라이버 자동 설치 기능은 추가하지 않았습니다.

**[설치·수정 내용·검증 범위·빌드 방법](emulator/README-KO.md)**

## 스크린샷

실제 PC 실행에서 얻은 화면입니다. SECA OS와 하단 자막은 최신 수정본이며, 이름 입력·도입부 대사는 작업 중 확인한 화면입니다. APK에서 모든 화면을 다시 촬영한 자료는 아닙니다.

| 한글 조합 이름 입력 | 시나리오 대사 |
| --- | --- |
| ![한글 이름 입력](docs/screenshots/name-entry.png) | ![한국어 시나리오](docs/screenshots/dialogue.png) |

| SECA OS 메일 | 저장·불러오기 |
| --- | --- |
| ![메일](docs/screenshots/seca-mail.png) | ![저장과 불러오기](docs/screenshots/seca-save-load.png) |

| 업무 | 종료 |
| --- | --- |
| ![업무](docs/screenshots/seca-job.png) | ![종료](docs/screenshots/seca-exit.png) |

![하단 중앙 한국어 가사](docs/screenshots/song-bottom.png)

## 검증 범위와 남은 부분

- 배포 EXE에 일본판 전체 ISO와 compact XISO를 각각 넣어 **동일한 최종 SHA-256**의 이미지를 생성했습니다. 원본 보존, 잘못된 입력·덮어쓰기 거부, 취소 시 정리도 확인했습니다.
- 원래 게임 코드로 전체 대사26108조건과 글자 업로드856083회, 총14862개 글리프를 검사했습니다. 검수 조건에서 대사창 넘침과 캐시 경계 초과는0건입니다.
- PC에서 최신 SECA OS5문구와 좌우 전환, 실제 로드된 글자 모델과 메모리 공간을 확인했습니다. v0.85에서 적용한 SECA OS4개 NJ 자원과 나머지 영상·이미지를 그대로 유지합니다.
- Android APK는 이전 기기 시험에서 Nova / Android13 / Adreno740으로 즉시 종료 지점을 통과해 타이틀·메뉴까지 확인했고 사용자가 작동을 확인했습니다. 이번 게시 과정에서는 서명·코어·대응 소스와 회귀검사를 다시 확인했습니다.

**v0.861은 전체 게임 완주 검수를 마친 최종판이 아닙니다.** 일부 배경·소품·보존 지정 이미지의 일본어는 유지합니다. 영상 내부 문구 전체를 다시 그리는 작업은 보류되어 있으며, 사용이 확인되지 않은 구형 문구는 그대로 두었습니다. 최신 v0.861의 Android 재시험·Xbox 실기 실행·전체 플레이 검수는 완료되지 않았습니다.

## SHA-256

| 이미지 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
{original}

EXE·APK·차분·소스 ZIP의 값은 [docs/HASHES.md](docs/HASHES.md)와 [SHA256SUMS.txt](SHA256SUMS.txt)에 있습니다.

## 패처 소스 실행·빌드

Python3.10이상에서 사용할 수 있습니다. 릴리스의 `Rent-A-Hero-No1-Kr-patch-data-v0.861.zip`을 받아 **압축을 풀지 말고** `patcher/patch-data.zip`으로 저장합니다.

```powershell
python patcher/patcher.py
python -m pip install -r requirements-build.txt
powershell -ExecutionPolicy Bypass -File tools/build_patcher.ps1
```

차분 데이터 재생성은 원본 추출물과 검증된 한국어화 작업 폴더가 필요합니다. `tools/build_patch_data.py --project 작업폴더`로 만들 수 있습니다. 에뮬레이터 빌드 절차는 대응 소스 ZIP의 `BUILD.txt`에 있습니다.

## 출처

원작: SEGA / 렌타 히어로 No.1 Xbox 일본판. 비공식 한국어화 프로젝트입니다.

에뮬레이터: [rfandango/hakuX v1.3.0](https://github.com/rfandango/hakuX/tree/v1.3.0). 글꼴·자체 패처·APK의 라이선스는 [THIRD_PARTY.md](THIRD_PARTY.md)와 각 라이선스 파일을 참고하세요.
'''
    (ROOT/'README.md').write_text(readme,encoding='utf8')
    image=f'{REPO}/raw/v0.861/docs/screenshots/'
    release=f'''![한국어 타이틀]({image}title.png)

# 렌타 히어로 No.1 Xbox 한국어 패치 v0.861

일본판 원본 ISO/XISO에 적용하는 Windows EXE 패처와 Android용 개조 hakuX APK를 제공합니다.

- 시나리오·게임 문구·메일·주요 메뉴, 한글 자모 조합 이름 입력.
- `틈`·`이` 등의 오른쪽 획이 사라지던 글자 캐시 경계 오류 수정.
- SECA OS 메일·종료·업무·저장·불러오기5문구 수정, 진입/전환 자원4벌에 반영.
- 가사43개를 하단 중앙으로 배치.

## v0.861에서 고친 문제

![수정 전후 확대]({image}donate-strokes-v0861.png)

v0.86의 은행과 SECA 상점에서 **기부** 위에 원래 일본어 획이 하나씩 남아 겹친 문제를 수정했습니다. 메뉴 모델의 해당 획 두 개만 숨겼습니다. 글꼴·크기·배경·금액 표시를 유지하며, v0.86과 비교하면 **디스크 전체에서2바이트만 바뀝니다.** 다른1449개 파일과 실행파일도 같습니다.

은행 **예금·인출·기부**, SECA 상점 **기부·대여료**를 PC에서 다시 확인했습니다. 앞서 작업한 SECA OS 20문구도 함께 대조해 총25문구·6파일·21그룹의 원래 획이 모두 처리됐는지 검사했습니다. 원래 상점 글자29개 구성요소 중 하나라도 누락시키면 빌드가 중단됩니다.

[원인·검증 상세]({REPO}/blob/v0.861/docs/SHOP-GLYPH-FIX.md)

![기부·대여료]({image}shop-seca-v0861.png)
![예금·인출·기부]({image}shop-bank-v0861.png)

일본판 원본에 새 패처를 적용하고 게임을 완전히 종료한 뒤 일반 게임 세이브로 이어가세요. 이전 중간 저장 상태(savestate)는 이전 메뉴 모델을 되살릴 수 있습니다. APK는 같은 QA2이며 다시 설치할 필요가 없습니다. 이번 수정의 Android 해당 장면 재시험은 수행하지 않았습니다.

## 받는 파일

1. **게임 패치:** `Rent-A-Hero-No1-Kr-Patcher-v0.861.exe`를 Windows에서 실행하고 일본판 원본을 선택합니다. Python이나 별도 차분 파일 없이 사용합니다.
2. **Android 실행:** `hakuX-Integrated-QA2-RentHero-20261202.apk`를 설치합니다. 기존 DVD 인증 재시도 후 종료 문제를 수정한 비공식 QA2입니다.
3. **APK 대응 소스:** `hakuX-Integrated-QA2-RentHero-source-20261202.zip`.
4. **개발자용 차분:** `Rent-A-Hero-No1-Kr-patch-data-v0.861.zip`. EXE 사용자에게는 별도 다운로드가 필요 없습니다.
5. **검증:** `SHA256SUMS.txt`.

[패치·설치 설명]({REPO}/tree/v0.861#패치-방법) · [개조 APK 상세]({REPO}/blob/v0.861/emulator/README-KO.md)

## 스크린샷

![한글 이름 입력]({image}name-entry.png)
![한국어 대사]({image}dialogue.png)
![메일]({image}seca-mail.png)
![저장과 불러오기]({image}seca-save-load.png)
![하단 가사]({image}song-bottom.png)

SECA OS·하단 자막은 최신 PC 실행 화면이며, 이름 입력·도입부는 작업 중 실제 실행 화면입니다.

## 확인한 범위

배포 EXE로 원본 전체 ISO와 compact XISO에서 동일한 결과를 만들었으며, 파일1451개와 차분{delta["patch_files"]}개·최종 해시를 검증했습니다. 최신 UI는 PC에서 확인했고 APK는 이전 기기 부팅 기록과 이번 서명·코어·소스·회귀검사 결과를 함께 제공합니다.

전체 게임 완주·최신 Android 재시험·Xbox 실기 검수는 완료되지 않았습니다. 보존 지정 배경·소품과 일부 구형 문구·영상 내부의 일본어는 남아 있습니다. APK 자체 버전은 `1.3.0-integrated-qa2-rentfix`이며 게임 패치 v0.861과 별개입니다.

## SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
{rows}

| 이미지 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
{original}

원본 게임 이미지·BIOS·세이브·서명 개인 키는 포함하지 않습니다. hakuX의 전체 대응 소스·의존성·빌드 스크립트·라이선스는 첨부 소스 ZIP에 있습니다.
'''
    (ROOT/'docs/RELEASE-v0.861.md').write_text(release,encoding='utf8')
    (ROOT/'docs/verification/release-assets.json').write_text(json.dumps(dict(version=TAG,assets=records),indent=2)+'\n',encoding='utf8')
    print('README, release notes,4 asset hashes and screenshots linked')

if __name__=='__main__':main()
