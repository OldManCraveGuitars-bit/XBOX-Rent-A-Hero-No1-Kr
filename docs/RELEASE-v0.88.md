![한국어 타이틀](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.88/docs/screenshots/title.png)

# 렌타 히어로 No.1 Xbox 한국어 패치 v0.88

일본판 원본 ISO/XISO에 적용하는 Windows EXE 패처와 Android용 개조 hakuX APK를 제공합니다.

- 시나리오·게임 문구·메일·주요 메뉴, 한글 자모 조합 이름 입력.
- `틈`·`이` 등의 오른쪽 획이 사라지던 글자 캐시 경계 오류 수정.
- SECA OS 메일·종료·업무·저장·불러오기5문구 수정, 진입/전환 자원4벌에 반영.
- 가사43개를 하단 중앙으로 배치.

## v0.88에서 고친 문제

- 폭탄 해제 **시작 안내·첫째/둘째/셋째/마지막 잠금 해제 결과**, 총5문구를 한국어화했습니다. 원문의 녹색·색상 복원과 줄바꿈을 유지합니다.
- 추가로 발견한 **메시지 창·효과음 오류 안내2개**를 한국어화하고 원래 버튼 대기를 유지했습니다.
- 글자색 제어 코드를 제외하고 고유 문구2개인 묶음을 건너뛰던 추출 조건을 수정했습니다. 등록 문구2,244개를 실제 데이터와 대조했고, 제어 코드17종을 포함한 문자열 묶음77개와 원시 후보415개를 검수했습니다. 원시 후보에는 숫자·모델·이미 검토한 구형 문구도 포함됩니다.
- 기존 글꼴·본문·메뉴·이미지·음원·가사·영상은 유지합니다. v0.87 대비 실행파일의 두 문자열 묶음만 바뀌었습니다.

![폭탄 해제 안내](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.88/docs/screenshots/bomb-intro-v088.png)

[수정·검증 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/v0.88/docs/MINIGAME-TEXT-FIX.md)

일본판 원본에 새 패처를 적용한 뒤 완전히 종료하고 일반 게임 세이브로 이어가세요. APK는 같은 QA2이며 다시 설치할 필요가 없습니다. 이번 수정의 Android 해당 장면 재시험은 수행하지 않았습니다.

## 받는 파일

1. **게임 패치:** `Rent-A-Hero-No1-Kr-Patcher-v0.88.exe`를 Windows에서 실행하고 일본판 원본을 선택합니다. Python이나 별도 차분 파일 없이 사용합니다.
2. **Android 실행:** `hakuX-Integrated-QA2-RentHero-20261202.apk`를 설치합니다. 기존 DVD 인증 재시도 후 종료 문제를 수정한 비공식 QA2입니다.
3. **APK 대응 소스:** `hakuX-Integrated-QA2-RentHero-source-20261202.zip`.
4. **개발자용 차분:** `Rent-A-Hero-No1-Kr-patch-data-v0.88.zip`. EXE 사용자에게는 별도 다운로드가 필요 없습니다.
5. **검증:** `SHA256SUMS.txt`.

[패치·설치 설명](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/tree/v0.88#패치-방법) · [개조 APK 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/v0.88/emulator/README-KO.md)

## 스크린샷

![한글 이름 입력](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.88/docs/screenshots/name-entry.png)
![한국어 대사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.88/docs/screenshots/dialogue.png)
![메일](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.88/docs/screenshots/seca-mail.png)
![저장과 불러오기](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.88/docs/screenshots/seca-save-load.png)
![하단 가사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.88/docs/screenshots/song-bottom.png)

폭탄 해제 안내는 v0.88 PC 실행 화면입니다. SECA OS·하단 자막·이름 입력·도입부는 이전 작업의 실제 실행 화면이며 해당 자원은 유지됩니다.

## 확인한 범위

배포 EXE로 원본 전체 ISO와 compact XISO에서 동일한 결과를 만들었으며, 파일1451개와 차분114개·최종 해시를 검증했습니다. 폭탄 안내는 PC에서 확인했고 APK는 이전 기기 부팅 기록과 이번 서명·코어·소스·회귀검사 결과를 함께 제공합니다.

전체 게임 완주·최신 Android 재시험·Xbox 실기 검수는 완료되지 않았습니다. 보존 지정 배경·소품과 일부 구형 문구·영상 내부의 일본어는 남아 있습니다. APK 자체 버전은 `1.3.0-integrated-qa2-rentfix`이며 게임 패치 v0.88과 별개입니다.

## SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| [Rent-A-Hero-No1-Kr-Patcher-v0.88.exe](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.88/Rent-A-Hero-No1-Kr-Patcher-v0.88.exe) | 121,417,486 | `253a279adf0d0bd1f8ff8ae4d2938fe469b9b8e3c593fdcd6deb75dece55acc0` |
| [Rent-A-Hero-No1-Kr-patch-data-v0.88.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.88/Rent-A-Hero-No1-Kr-patch-data-v0.88.zip) | 109,681,796 | `66f5827a4101fd2d21d3259059528e476f57e267945cc2ecfb2baff5a5480870` |
| [hakuX-Integrated-QA2-RentHero-20261202.apk](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.88/hakuX-Integrated-QA2-RentHero-20261202.apk) | 7,043,451 | `b58d5ad610e5395832014ea79c29ad150ef230343156a2f96fa1557f61a69c09` |
| [hakuX-Integrated-QA2-RentHero-source-20261202.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.88/hakuX-Integrated-QA2-RentHero-source-20261202.zip) | 44,158,013 | `c2295d7fbd0ba66f54090b9a56c0e39455f487b5b7a8593c178226370a6fd4e5` |

| 이미지 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| 일본판 원본 전체 ISO | 7,825,162,240 | `4fdc1663078327dbb045d48eb38022bc736e2fda4aadcbd4fcdb11f6bfe23047` |
| v0.88 패치 결과 XISO | 2,482,765,824 | `806bc4b9a2d468b0a6652c103b2ed25479a9620a79da47b37ffbf14e59fa641f` |

원본 게임 이미지·BIOS·세이브·서명 개인 키는 포함하지 않습니다. hakuX의 전체 대응 소스·의존성·빌드 스크립트·라이선스는 첨부 소스 ZIP에 있습니다.
