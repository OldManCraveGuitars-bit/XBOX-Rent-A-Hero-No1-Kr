## Android 통합 QA2 코드 13 · 2026-12-16

**[Android APK 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/hakuX-Integrated-QA2-code13.apk)** · [대응 소스와 라이선스](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/hakuX-Integrated-QA2-code13-source.zip) · [SHA-256](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/hakuX-Integrated-QA2-code13-SHA256SUMS.txt)

중간 저장 후 캐시를 정리하는 시간을 줄였습니다. 스파이크아웃에서는 로그아웃해도 열려 있는 Xbox Live 캐시 파일 때문에 중간 저장이 막히던 문제도 고쳤습니다. 실제 게임 세이브를 기록 중일 때는 계속 중간 저장을 차단합니다.

게임 중 **뒤로 가기 → Save state → 빈 슬롯**으로 저장하고 **Load state**에서 같은 슬롯을 불러오세요. 첫 저장은 캐시 복사에 몇 초 걸릴 수 있습니다. 저장이 끝날 때까지 앱을 종료하지 마세요.

**hakuX Integrated QA2**를 한 번 설치하면 령 II, 환마 귀무자, 렌타 히어로 No.1, 스파이크아웃을 실행할 수 있습니다.

- **기존 통합 QA2를 쓰고 있다면** 앱을 삭제하지 말고 업데이트하세요. 같은 패키지와 서명을 사용해 기존 설정과 세이브를 유지합니다.
- **QA1, FFII QA, Spikeout KR 또는 공식 앱을 쓴다면** QA2가 별도 설치됩니다. 원래 앱의 Xbox 하드 디스크 메뉴에서 일반 세이브를 ZIP으로 내보내고 QA2로 가져오세요. 같은 슬롯은 교체되므로 먼저 백업하고, 새 앱에서 불러오기를 확인할 때까지 기존 앱을 보관하세요.
- hakuX 1.3.0 기반 비공식 테스트판입니다. ARM64 Android 9 이상과 Vulkan 지원 GPU가 필요합니다. 기존 드라이버 설정을 유지하며 Turnip을 자동 설치하지 않습니다. 기기에 따라 별도 호환 드라이버가 필요할 수 있습니다.

령 II 촬영 화면 백화, 귀무자 배경 가림, 렌타 히어로 부팅 문제와 스파이크아웃 실행 파일 로드 제한 수정을 유지했습니다. 스파이크아웃 동영상의 대사를 양쪽에서 들을 수 있고 트레이닝 중 캐릭터도 바꿀 수 있습니다.

게임 패치와 패처는 기존 v1.1 버전을 그대로 사용하세요. 이전 APK와 대응 소스는 보관용입니다. 새 APK는 `1.3.0-integrated-qa2-savefix`(코드 13)입니다. APK SHA-256은 `2eb3a23db61df7eda73d991a3dc5581c5703041fac941ae721c6f23e4aaa9b52`입니다.

![한국어 타이틀](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v1.1/docs/screenshots/title.png)

# 렌타 히어로 No.1 — 비공식 한글패치 v1.1 정식버전

시나리오·게임 문구·메일·주요 메뉴와 타이틀을 한국어화하고, 한글 자모 조합 이름 입력과 노래 가사 자막을 지원합니다. 원작의 글자 크기·굵기를 유지하며 반각 공백과 대사창 줄바꿈을 적용합니다. v1.1에는 현대식 스틱 조작, 카메라 개선, 적 고정, 인카운트 전환과 64MB 메모리 수정이 포함됩니다.

기존 시나리오 고유 문구 7,057개, 실행파일 문구 2,244개, 메일 184통/3,835행의 한국어화와 폭탄 해제·SECA OS·아이템 박스·상점 메뉴 수정을 이어받습니다. 한자 입력 탭 대신 최대 8글자의 한글 조합 이름을 만들 수 있습니다.

## v0.88 이후 수정·추가 내용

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

## 조작

| 입력 | 동작 |
| --- | --- |
| 왼쪽 스틱 | 필드 360도 이동. 스토리 전투·배틀 모드에서는 원작 십자키와 같은 8방향 이동 |
| L3 한 번 | 대시 시작. 버튼을 놓아도 유지하고, 스틱을 중립으로 놓으면 해제 |
| 오른쪽 스틱 | 원작 구도를 기준으로 카메라 회전. 상하·좌우 반전 적용 |
| 전투 중 R3 | 가까운 적 고정 / 다시 누르면 해제 |
| 고정 중 오른쪽 스틱 좌우 | 다음 적 선택. 중립으로 되돌린 뒤 다시 기울이면 다음 선택 |
| LB / Xbox 흰색(White) 버튼 | 랜덤 인카운트 켜기·끄기. 한글 알림을 잠시 표시 |

## 다운로드 파일

| 파일 | 용도 |
| --- | --- |
| `Rent-A-Hero-No1-Kr-Patcher-v1.1.exe` | 차분이 내장된 Windows 독립 실행 패처 |
| `Rent-A-Hero-No1-Kr-patch-data-v1.1.zip` | 소스 실행·패처 재빌드용 차분. EXE 사용자는 별도 다운로드 불필요 |
| `hakuX-Integrated-QA2-code13.apk` | **권장** · ARM64용 통합 QA2 업데이트 |
| `hakuX-Integrated-QA2-code13-source.zip` | 새 QA2 대응 소스와 빌드 안내 |
| `hakuX-Integrated-QA2-code13-SHA256SUMS.txt` | 새 APK와 대응 소스의 SHA-256 |
| `hakuX-Integrated-QA2-RentHero-20261202.apk` | 이전 QA2 코드 11 보관용 |
| `hakuX-Integrated-QA2-RentHero-source-20261202.zip` | 이전 QA2 코드 11 대응 소스 |
| `SHA256SUMS.txt` | 기존 패처·차분과 이전 QA2 파일의 SHA-256 |

원본 게임 ISO·BIOS·사용자 세이브·서명 개인 키는 배포하지 않습니다.

## 패치 방법

1. 보유한 **Xbox 일본판 원본 ISO 또는 같은 내용의 compact XISO**를 준비합니다. 기존 한글판에 덧씌우지 않습니다.
2. Windows에서 `Rent-A-Hero-No1-Kr-Patcher-v1.1.exe`를 실행합니다. Python 설치와 별도 차분 다운로드는 필요 없습니다.
3. 원본과 새 저장 위치를 선택하고 **한국어 패치 시작**을 누릅니다. 여유 공간은 3GB 이상 확보하세요.
4. 패처가 원본 1,451개 파일을 검사하고 114개 파일의 차분과 자막 데이터 1개를 적용한 뒤 최종 해시를 검사합니다. 원본·기존 출력 파일은 덮어쓰지 않습니다.
5. 완성된 `Rent-A-Hero-No1-KO-v1.1.xiso.iso`를 실행합니다. 결과 크기는 **2,483,879,936 bytes**입니다.

**새 이미지로 완전히 다시 부팅한 뒤 게임 내 일반 저장을 불러오세요.** 기존 에뮬레이터 강제저장은 이전 실행 코드와 메모리 배치까지 복원합니다. 일반 게임 세이브의 타이틀 ID·형식은 유지합니다.

Android에서는 QA2 코드 13을 권장합니다. LB가 흰색(White), L3/R3가 스틱 버튼으로 연결되어 있어야 합니다.
Xbox 본체에서는 개조 게임을 실행할 수 있는 환경이 필요합니다. 게임 폴더로 실행할 경우 파일을 전부 복사하고 **KR_SONG.BIN을 DEFAULT.XBE와 같은 폴더에 포함**하세요.

## 검증한 범위

- 사용자가 노바에서 r8로 **엔딩까지 플레이 완료**했다고 확인했습니다. v1.1의 실제 게임 파일은 그 r8과 전부 같습니다.
- 일본판 원본 전체 ISO와 compact XISO를 배포 EXE로 각각 패치해 동일한 최종 SHA-256을 확인했습니다. 원본 보존·덮어쓰기 거부·잘못된 입력과 손상된 XBE 거부·취소·배치 겹침/범위 초과 거부도 검사했습니다.
- 실행파일 섹션 18개의 검증값, 가상주소 범위·타이틀 ID·지역/매체 설정·TLS·스택/힙 설정·저장 코드 보존을 확인했습니다. 디스크 파일 1,452개의 범위·겹침·이름 길이와 추가 자막 데이터의 모든 프레임을 검사했습니다.
- 64MB 조건에서 Xbox BIOS·실제 Xbox 커널을 사용하는 PC 에뮬레이터로 최종 ISO를 새로 부팅했습니다. 로드된 런타임 코드·압축 데이터 658,888바이트와 연결 지점, NtOpenFile/NtReadFile/NtClose의 커널 연결을 대조했습니다. 검사에는 HDD·EEPROM 복사본을 사용했고 원본 해시를 보존했습니다.
- 컴파일된 x86 코드로 글리프·경계·캐시 검사 15,409건, 이동·전투·카메라 검사 268건, 실제 메뉴 호출 22건과 자막 43장의 픽셀을 확인했습니다. 저장 UI의 기존 96개 배치·272개 숫자 그리기·2,560개 필터 검사를 유지하는 코드도 보존했습니다.

**Xbox 본체에서 직접 실행한 검증은 아직 없습니다.** 위 검사는 실기와 관련된 데이터·64MB 조건 및 네이티브 커널 호환 검증이며 모든 본체·BIOS 조합의 동작을 보증하는 의미는 아닙니다.

일부 배경·소품·보존 지정 이미지의 일본어와 사용 여부가 확인되지 않은 구형 문구는 원문을 유지합니다. 영상 내부 문구 전체를 다시 그리는 작업도 보류 상태입니다. 주제곡 가사 자막은 포함되어 있습니다.

## 화면

![적 고정](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v1.1/docs/screenshots/modern-target-lock.png)
![인카운트 전환](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v1.1/docs/screenshots/modern-encounter-off.png)
![한글 이름 입력](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v1.1/docs/screenshots/name-entry.png)
![한국어 대사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v1.1/docs/screenshots/dialogue.png)
![엔딩 보컬 표기 — ISO 디코딩](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v1.1/docs/screenshots/ending-vocals-v11.png)

[전체 화면·설치 설명](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/tree/v1.1) · [APK 설명](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/main/emulator/README-KO.md)

## SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| [Rent-A-Hero-No1-Kr-Patcher-v1.1.exe](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/Rent-A-Hero-No1-Kr-Patcher-v1.1.exe) | 121,623,132 | `fad0c4a44e5c1ec53f6e4c935f28093f672ecae4eea634d4f5059546b26acda6` |
| [Rent-A-Hero-No1-Kr-patch-data-v1.1.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/Rent-A-Hero-No1-Kr-patch-data-v1.1.zip) | 109,885,631 | `1fff90e1cd97ea9d0868b17e3439edd016f8098a19bff391ef5b0c5aaef13264` |
| [hakuX-Integrated-QA2-code13.apk](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/hakuX-Integrated-QA2-code13.apk) | 7,043,451 | `2eb3a23db61df7eda73d991a3dc5581c5703041fac941ae721c6f23e4aaa9b52` |
| [hakuX-Integrated-QA2-code13-source.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/hakuX-Integrated-QA2-code13-source.zip) | 44,166,844 | `dd791d0cfb473532474cc9c1b635a6b975ee20bec9a3fba9d3bad420c6a74371` |
| [hakuX-Integrated-QA2-RentHero-20261202.apk](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/hakuX-Integrated-QA2-RentHero-20261202.apk) | 7,043,451 | `b58d5ad610e5395832014ea79c29ad150ef230343156a2f96fa1557f61a69c09` |
| [hakuX-Integrated-QA2-RentHero-source-20261202.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/hakuX-Integrated-QA2-RentHero-source-20261202.zip) | 44,158,013 | `c2295d7fbd0ba66f54090b9a56c0e39455f487b5b7a8593c178226370a6fd4e5` |

### 롬 패치 전·후 SHA-256

| 구분 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| 패치 전 · 일본판 원본 전체 ISO | 7,825,162,240 | `4fdc1663078327dbb045d48eb38022bc736e2fda4aadcbd4fcdb11f6bfe23047` |
| 패치 전 · 검증용 일본판 compact XISO | 2,480,340,992 | `e739a3e23e4c91323541bbdc302f1f76baa678525c00134c2fb5be0af1af6dc7` |
| 패치 후 · v1.1 한국어 XISO | 2,483,879,936 | `f598be15d49dad59825af113f10e80c8ca3bec76072eac0d659bf666c57c5bb8` |

compact 원본의 전체 해시는 디스크 배치에 따라 달라질 수 있습니다. 표의 값은 EXE 검증에 사용한 이미지 기준입니다. 원본 게임 이미지는 배포하지 않습니다.

패치 결과 XISO: **2,483,879,936 bytes**

`f598be15d49dad59825af113f10e80c8ca3bec76072eac0d659bf666c57c5bb8`

[원본·전체 해시 목록](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/main/docs/HASHES.md)

한글화: **기타 깎는 노인**. SEGA와 무관한 비공식 패치이며 원본 게임 이미지는 포함하지 않습니다.
