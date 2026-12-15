![한국어 타이틀](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/title.png)

# 렌타 히어로 No.1 Xbox 한국어 패치 v0.86

## Android 통합 QA2 코드 13 · 2026-12-16

**[Android APK 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.86/hakuX-Integrated-QA2-code13.apk)** · [대응 소스와 라이선스](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.86/hakuX-Integrated-QA2-code13-source.zip) · [SHA-256](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.86/hakuX-Integrated-QA2-code13-SHA256SUMS.txt)

기존 QA2를 삭제하지 말고 업데이트하세요. 게임 패치 파일은 바뀌지 않았습니다. 릴리스에서 `code13`이 붙은 APK를 선택하세요.

중간 저장 후 캐시를 정리하는 시간을 줄였습니다. 스파이크아웃에서는 로그아웃해도 열려 있는 Xbox Live 캐시 파일 때문에 중간 저장이 막히던 문제도 고쳤습니다. 실제 게임 세이브를 기록 중일 때는 계속 중간 저장을 차단합니다.

게임 중 **뒤로 가기 → Save state → 빈 슬롯**으로 저장하고 **Load state**에서 같은 슬롯을 불러오세요. 첫 저장은 캐시 복사에 몇 초 걸릴 수 있습니다. 저장이 끝날 때까지 앱을 종료하지 마세요.

일본판 원본 ISO/XISO에 적용하는 Windows EXE 패처와 Android용 개조 hakuX APK를 제공합니다.

- 시나리오·게임 문구·메일·주요 메뉴, 한글 자모 조합 이름 입력.
- `틈`·`이` 등의 오른쪽 획이 사라지던 글자 캐시 경계 오류 수정.
- SECA OS 메일·종료·업무·저장·불러오기5문구 수정, 진입/전환 자원4벌에 반영.
- 가사43개를 하단 중앙으로 배치.

## v0.86에서 고친 문제

SECA 상점의 **기부·대여료**, 은행의 **예금·인출·기부** 등5개 메뉴 글자 모델을 한국어화했습니다. 원작 크기 안에서 비율을 유지하며 배경·테두리·애니메이션을 보존합니다.

`고드` 아래 잔상은 금액 글자판 가장자리의 미초기화 픽셀이 원인이었습니다. 원본 일본판에도 있는 초기화 누락을 고쳐 해당 글자판만 투명하게 비웁니다. 금액·글꼴·크기·위치·반각 공백과 v0.851 선택지 수정은 유지합니다.

원래 Xbox 코드로8가지 초기화 상태와96가지 금액 출력을 비교했습니다. 실제 PC 실행에서 상점·은행 메뉴와 여백을 확인했습니다. v0.851 대비 XBE와 메뉴 모델2개만 변경했고 나머지1448개 파일은 동일합니다. Android의 해당 장면 재시험은 수행하지 않았습니다.

[원인·검증 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/v0.86/docs/SHOP-UI-FIX.md)

![기부·대여료](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/shop-seca-v086.png)
![예금·인출·기부](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/shop-bank-v086.png)
![일반 상점 금액 표시](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/shop-money-v086.png)

일본판 원본에 새 패처를 적용한 뒤 게임을 완전히 종료하고 새 이미지로 부팅하세요. 일반 게임 세이브는 계속 사용할 수 있습니다. 이전 중간 저장 상태(savestate)는 이전 실행 파일·글자판을 되살릴 수 있습니다.

## 받는 파일

1. **게임 패치:** `Rent-A-Hero-No1-Kr-Patcher-v0.86.exe`를 Windows에서 실행하고 일본판 원본을 선택합니다. Python이나 별도 차분 파일 없이 사용합니다.
2. **Android 실행:** `hakuX-Integrated-QA2-code13.apk`를 설치합니다. 기존 DVD 인증 재시도 후 종료 문제를 수정한 비공식 QA2입니다.
3. **APK 대응 소스:** `hakuX-Integrated-QA2-code13-source.zip`.
4. **개발자용 차분:** `Rent-A-Hero-No1-Kr-patch-data-v0.86.zip`. EXE 사용자에게는 별도 다운로드가 필요 없습니다.
5. **검증:** `SHA256SUMS.txt`.

[패치·설치 설명](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/tree/v0.86#패치-방법) · [개조 APK 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/main/emulator/README-KO.md)

## 스크린샷

![한글 이름 입력](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/name-entry.png)
![한국어 대사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/dialogue.png)
![메일](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/seca-mail.png)
![저장과 불러오기](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/seca-save-load.png)
![하단 가사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/song-bottom.png)

SECA OS·하단 자막은 최신 PC 실행 화면이며, 이름 입력·도입부는 작업 중 실제 실행 화면입니다.

## 확인한 범위

배포 EXE로 원본 전체 ISO와 compact XISO에서 동일한 결과를 만들었으며, 파일1451개와 차분113개·최종 해시를 검증했습니다. 최신 UI는 PC에서 확인했고 기존 APK 검증 기록은 당시 공개한 버전 기준입니다.

전체 게임 완주·최신 Android 재시험·Xbox 실기 검수는 완료되지 않았습니다. 보존 지정 배경·소품과 일부 구형 문구·영상 내부의 일본어는 남아 있습니다. APK 자체 버전은 `1.3.0-integrated-qa2-savefix`이며 게임 패치 v0.86과 별개입니다.

## SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| [Rent-A-Hero-No1-Kr-Patcher-v0.86.exe](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.86/Rent-A-Hero-No1-Kr-Patcher-v0.86.exe) | 121,414,098 | `91f2b1e67292aab2b0650b83be5cfcb86e4008469a9a176b0d7cce93496a9c8b` |
| [Rent-A-Hero-No1-Kr-patch-data-v0.86.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.86/Rent-A-Hero-No1-Kr-patch-data-v0.86.zip) | 109,677,185 | `1e292b4eebe3a1923e5bac6389cd8d8359159ae8833d7f56adf2eb7a35736b36` |
| [hakuX-Integrated-QA2-code13.apk](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.86/hakuX-Integrated-QA2-code13.apk) | 7,043,451 | `2eb3a23db61df7eda73d991a3dc5581c5703041fac941ae721c6f23e4aaa9b52` |
| [hakuX-Integrated-QA2-code13-source.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.86/hakuX-Integrated-QA2-code13-source.zip) | 44,166,844 | `dd791d0cfb473532474cc9c1b635a6b975ee20bec9a3fba9d3bad420c6a74371` |

| 이미지 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| 일본판 원본 전체 ISO | 7,825,162,240 | `4fdc1663078327dbb045d48eb38022bc736e2fda4aadcbd4fcdb11f6bfe23047` |
| v0.86 패치 결과 XISO | 2,482,765,824 | `f3ece767b380bdf90cdb46a56016e3f9ce76472719d95c9a9143b4e5d15fc0be` |

원본 게임 이미지·BIOS·세이브·서명 개인 키는 포함하지 않습니다. hakuX의 전체 대응 소스·의존성·빌드 스크립트·라이선스는 첨부 소스 ZIP에 있습니다.
