![한국어 타이틀](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/title.png)

# 렌타 히어로 No.1 Xbox 한국어 패치 v0.861

## Android 통합 QA2 코드 13 · 2026-12-16

**[Android APK 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.861/hakuX-Integrated-QA2-code13.apk)** · [대응 소스와 라이선스](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.861/hakuX-Integrated-QA2-code13-source.zip) · [SHA-256](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.861/hakuX-Integrated-QA2-code13-SHA256SUMS.txt)

기존 QA2를 삭제하지 말고 업데이트하세요. 게임 패치 파일은 바뀌지 않았습니다. 릴리스에서 `code13`이 붙은 APK를 선택하세요.

중간 저장 후 캐시를 정리하는 시간을 줄였습니다. 스파이크아웃에서는 로그아웃해도 열려 있는 Xbox Live 캐시 파일 때문에 중간 저장이 막히던 문제도 고쳤습니다. 실제 게임 세이브를 기록 중일 때는 계속 중간 저장을 차단합니다.

게임 중 **뒤로 가기 → Save state → 빈 슬롯**으로 저장하고 **Load state**에서 같은 슬롯을 불러오세요. 첫 저장은 캐시 복사에 몇 초 걸릴 수 있습니다. 저장이 끝날 때까지 앱을 종료하지 마세요.

일본판 원본 ISO/XISO에 적용하는 Windows EXE 패처와 Android용 개조 hakuX APK를 제공합니다.

- 시나리오·게임 문구·메일·주요 메뉴, 한글 자모 조합 이름 입력.
- `틈`·`이` 등의 오른쪽 획이 사라지던 글자 캐시 경계 오류 수정.
- SECA OS 메일·종료·업무·저장·불러오기5문구 수정, 진입/전환 자원4벌에 반영.
- 가사43개를 하단 중앙으로 배치.

## v0.861에서 고친 문제

![수정 전후 확대](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/donate-strokes-v0861.png)

v0.86의 은행과 SECA 상점에서 **기부** 위에 원래 일본어 획이 하나씩 남아 겹친 문제를 수정했습니다. 메뉴 모델의 해당 획 두 개만 숨겼습니다. 글꼴·크기·배경·금액 표시를 유지하며, v0.86과 비교하면 **디스크 전체에서2바이트만 바뀝니다.** 다른1449개 파일과 실행파일도 같습니다.

은행 **예금·인출·기부**, SECA 상점 **기부·대여료**를 PC에서 다시 확인했습니다. 앞서 작업한 SECA OS 20문구도 함께 대조해 총25문구·6파일·21그룹의 원래 획이 모두 처리됐는지 검사했습니다. 원래 상점 글자29개 구성요소 중 하나라도 누락시키면 빌드가 중단됩니다.

[원인·검증 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/v0.861/docs/SHOP-GLYPH-FIX.md)

![기부·대여료](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/shop-seca-v0861.png)
![예금·인출·기부](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/shop-bank-v0861.png)

일본판 원본에 새 패처를 적용하고 게임을 완전히 종료한 뒤 일반 게임 세이브로 이어가세요. 이전 중간 저장 상태(savestate)는 이전 메뉴 모델을 되살릴 수 있습니다. 이번 수정의 Android 해당 장면 재시험은 수행하지 않았습니다.

## 받는 파일

1. **게임 패치:** `Rent-A-Hero-No1-Kr-Patcher-v0.861.exe`를 Windows에서 실행하고 일본판 원본을 선택합니다. Python이나 별도 차분 파일 없이 사용합니다.
2. **Android 실행:** `hakuX-Integrated-QA2-code13.apk`를 설치합니다. 기존 DVD 인증 재시도 후 종료 문제를 수정한 비공식 QA2입니다.
3. **APK 대응 소스:** `hakuX-Integrated-QA2-code13-source.zip`.
4. **개발자용 차분:** `Rent-A-Hero-No1-Kr-patch-data-v0.861.zip`. EXE 사용자에게는 별도 다운로드가 필요 없습니다.
5. **검증:** `SHA256SUMS.txt`.

[패치·설치 설명](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/tree/v0.861#패치-방법) · [개조 APK 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/main/emulator/README-KO.md)

## 스크린샷

![한글 이름 입력](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/name-entry.png)
![한국어 대사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/dialogue.png)
![메일](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/seca-mail.png)
![저장과 불러오기](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/seca-save-load.png)
![하단 가사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/song-bottom.png)

SECA OS·하단 자막은 최신 PC 실행 화면이며, 이름 입력·도입부는 작업 중 실제 실행 화면입니다.

## 확인한 범위

배포 EXE로 원본 전체 ISO와 compact XISO에서 동일한 결과를 만들었으며, 파일1451개와 차분113개·최종 해시를 검증했습니다. 최신 UI는 PC에서 확인했고 기존 APK 검증 기록은 당시 공개한 버전 기준입니다.

전체 게임 완주·최신 Android 재시험·Xbox 실기 검수는 완료되지 않았습니다. 보존 지정 배경·소품과 일부 구형 문구·영상 내부의 일본어는 남아 있습니다. APK 자체 버전은 `1.3.0-integrated-qa2-savefix`이며 게임 패치 v0.861과 별개입니다.

## SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| [Rent-A-Hero-No1-Kr-Patcher-v0.861.exe](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.861/Rent-A-Hero-No1-Kr-Patcher-v0.861.exe) | 121,413,911 | `db6e8a29ad46d277dd410a7ac4830f244ddb5846b3f7d6d9ca31fcc5936feb3e` |
| [Rent-A-Hero-No1-Kr-patch-data-v0.861.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.861/Rent-A-Hero-No1-Kr-patch-data-v0.861.zip) | 109,677,178 | `be6d038e73f83ceca8cbe4b8c134b51c512289ffd2b8db4bfdb414411e5b338e` |
| [hakuX-Integrated-QA2-code13.apk](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.861/hakuX-Integrated-QA2-code13.apk) | 7,043,451 | `2eb3a23db61df7eda73d991a3dc5581c5703041fac941ae721c6f23e4aaa9b52` |
| [hakuX-Integrated-QA2-code13-source.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.861/hakuX-Integrated-QA2-code13-source.zip) | 44,166,844 | `dd791d0cfb473532474cc9c1b635a6b975ee20bec9a3fba9d3bad420c6a74371` |

| 이미지 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| 일본판 원본 전체 ISO | 7,825,162,240 | `4fdc1663078327dbb045d48eb38022bc736e2fda4aadcbd4fcdb11f6bfe23047` |
| v0.861 패치 결과 XISO | 2,482,765,824 | `2f6fbaa987c19ed64c8d9d7228d0aebaba660fc51aef1e5780086c551687ab82` |

원본 게임 이미지·BIOS·세이브·서명 개인 키는 포함하지 않습니다. hakuX의 전체 대응 소스·의존성·빌드 스크립트·라이선스는 첨부 소스 ZIP에 있습니다.
