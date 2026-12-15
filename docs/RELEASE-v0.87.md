![한국어 타이틀](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.87/docs/screenshots/title.png)

# 렌타 히어로 No.1 Xbox 한국어 패치 v0.87

## Android 통합 QA2 코드 13 · 2026-12-16

**[Android APK 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.87/hakuX-Integrated-QA2-code13.apk)** · [대응 소스와 라이선스](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.87/hakuX-Integrated-QA2-code13-source.zip) · [SHA-256](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.87/hakuX-Integrated-QA2-code13-SHA256SUMS.txt)

기존 QA2를 삭제하지 말고 업데이트하세요. 게임 패치 파일은 바뀌지 않았습니다. 릴리스에서 `code13`이 붙은 APK를 선택하세요.

중간 저장 후 캐시를 정리하는 시간을 줄였습니다. 스파이크아웃에서는 로그아웃해도 열려 있는 Xbox Live 캐시 파일 때문에 중간 저장이 막히던 문제도 고쳤습니다. 실제 게임 세이브를 기록 중일 때는 계속 중간 저장을 차단합니다.

게임 중 **뒤로 가기 → Save state → 빈 슬롯**으로 저장하고 **Load state**에서 같은 슬롯을 불러오세요. 첫 저장은 캐시 복사에 몇 초 걸릴 수 있습니다. 저장이 끝날 때까지 앱을 종료하지 마세요.

일본판 원본 ISO/XISO에 적용하는 Windows EXE 패처와 Android용 개조 hakuX APK를 제공합니다.

- 시나리오·게임 문구·메일·주요 메뉴, 한글 자모 조합 이름 입력.
- `틈`·`이` 등의 오른쪽 획이 사라지던 글자 캐시 경계 오류 수정.
- SECA OS 메일·종료·업무·저장·불러오기5문구 수정, 진입/전환 자원4벌에 반영.
- 가사43개를 하단 중앙으로 배치.

## v0.87에서 고친 문제

- 아이템 박스 **맡기기·꺼내기·교환·버리기·정렬**5개 탭을 일괄 한국어화했습니다. 원래 일본어 구성요소28개를 모두 처리해 남는 획이 없도록 했습니다.
- 저장창·대사창의 **넘김 화살표 아래 초록색 잔상**을 수정했습니다. 원본 그림판에서 이웃 아이콘이 섞이던 투명한 마지막 줄만 그리기 범위에서 제외합니다. 화살표 본체·위치·움직임과 다른 그림은 유지합니다.
- 메뉴30문구·7파일·26그룹의 원래 획을 대조했습니다. 상점·은행·아이템 박스의57개 원래 구성요소 중 하나라도 누락하면 빌드가 중단됩니다.

![아이템 박스](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.87/docs/screenshots/itembox-v087.png)
![저장창 화살표](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.87/docs/screenshots/save-load-v087.png)

[수정·검증 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/v0.87/docs/UI-BATCH-FIX.md)

일본판 원본에 새 패처를 적용한 뒤 완전히 종료하고 일반 게임 세이브로 이어가세요. 이번 수정의 Android 해당 장면 재시험은 수행하지 않았습니다.

## 받는 파일

1. **게임 패치:** `Rent-A-Hero-No1-Kr-Patcher-v0.87.exe`를 Windows에서 실행하고 일본판 원본을 선택합니다. Python이나 별도 차분 파일 없이 사용합니다.
2. **Android 실행:** `hakuX-Integrated-QA2-code13.apk`를 설치합니다. 기존 DVD 인증 재시도 후 종료 문제를 수정한 비공식 QA2입니다.
3. **APK 대응 소스:** `hakuX-Integrated-QA2-code13-source.zip`.
4. **개발자용 차분:** `Rent-A-Hero-No1-Kr-patch-data-v0.87.zip`. EXE 사용자에게는 별도 다운로드가 필요 없습니다.
5. **검증:** `SHA256SUMS.txt`.

[패치·설치 설명](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/tree/v0.87#패치-방법) · [개조 APK 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/main/emulator/README-KO.md)

## 스크린샷

![한글 이름 입력](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.87/docs/screenshots/name-entry.png)
![한국어 대사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.87/docs/screenshots/dialogue.png)
![메일](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.87/docs/screenshots/seca-mail.png)
![저장과 불러오기](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.87/docs/screenshots/seca-save-load.png)
![하단 가사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.87/docs/screenshots/song-bottom.png)

아이템 박스·불러오기 화살표는 v0.87 PC 실행 화면입니다. SECA OS·하단 자막·이름 입력·도입부는 이전 작업의 실제 실행 화면이며 해당 자원은 유지됩니다.

## 확인한 범위

배포 EXE로 원본 전체 ISO와 compact XISO에서 동일한 결과를 만들었으며, 파일1451개와 차분114개·최종 해시를 검증했습니다. 최신 UI는 PC에서 확인했고 기존 APK 검증 기록은 당시 공개한 버전 기준입니다.

전체 게임 완주·최신 Android 재시험·Xbox 실기 검수는 완료되지 않았습니다. 보존 지정 배경·소품과 일부 구형 문구·영상 내부의 일본어는 남아 있습니다. APK 자체 버전은 `1.3.0-integrated-qa2-savefix`이며 게임 패치 v0.87과 별개입니다.

## SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| [Rent-A-Hero-No1-Kr-Patcher-v0.87.exe](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.87/Rent-A-Hero-No1-Kr-Patcher-v0.87.exe) | 121,418,499 | `1a7557d83d29bd713dce66a1be8cc86250103656f965ce3e7ad33b898401d01a` |
| [Rent-A-Hero-No1-Kr-patch-data-v0.87.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.87/Rent-A-Hero-No1-Kr-patch-data-v0.87.zip) | 109,681,512 | `2a0c8546d734117102ce5e3e13bb6d6b1104cba39b99954e6c99089962cdc91f` |
| [hakuX-Integrated-QA2-code13.apk](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.87/hakuX-Integrated-QA2-code13.apk) | 7,043,451 | `2eb3a23db61df7eda73d991a3dc5581c5703041fac941ae721c6f23e4aaa9b52` |
| [hakuX-Integrated-QA2-code13-source.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.87/hakuX-Integrated-QA2-code13-source.zip) | 44,166,844 | `dd791d0cfb473532474cc9c1b635a6b975ee20bec9a3fba9d3bad420c6a74371` |

| 이미지 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| 일본판 원본 전체 ISO | 7,825,162,240 | `4fdc1663078327dbb045d48eb38022bc736e2fda4aadcbd4fcdb11f6bfe23047` |
| v0.87 패치 결과 XISO | 2,482,765,824 | `4a934d87216f461b1b3b0a7f9b7a480c226bd080e4b4dca0f33db3ea5accc0d7` |

원본 게임 이미지·BIOS·세이브·서명 개인 키는 포함하지 않습니다. hakuX의 전체 대응 소스·의존성·빌드 스크립트·라이선스는 첨부 소스 ZIP에 있습니다.
