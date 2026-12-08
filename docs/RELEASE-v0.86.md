![한국어 타이틀](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/title.png)

# 렌타 히어로 No.1 Xbox 한국어 패치 v0.86

일본판 원본 ISO/XISO에 적용하는 Windows EXE 패처와 Android용 개조 hakuX APK를 제공합니다.

- 시나리오·게임 문구·메일·주요 메뉴, 한글 자모 조합 이름 입력.
- `틈`·`이` 등의 오른쪽 획이 사라지던 글자 캐시 경계 오류 수정.
- SECA OS 메일·종료·업무·저장·불러오기5문구 수정, 진입/전환 자원4벌에 반영.
- 가사43개를 하단 중앙으로 배치.

## v0.86에서 고친 문제

SECA 상점의 **기부·대여료**, 은행의 **예금·인출·기부** 등5개 메뉴 글자 모델을 한국어화했습니다. 원작 크기 안에서 비율을 유지하며 배경·테두리·애니메이션을 보존합니다.

`고드` 아래 잔상은 금액 글자판 가장자리의 미초기화 픽셀이 원인이었습니다. 원본 일본판에도 있는 초기화 누락을 고쳐 해당 글자판만 투명하게 비웁니다. 금액·글꼴·크기·위치·반각 공백과 v0.851 선택지 수정은 유지합니다.

원래 Xbox 코드로8가지 초기화 상태와96가지 금액 출력을 비교했습니다. 실제 PC 실행에서 상점·은행 메뉴와 여백을 확인했습니다. v0.851 대비 XBE와 메뉴 모델2개만 변경했고 나머지1448개 파일은 동일합니다. APK는 같은 QA2이며 재설치할 필요가 없습니다. Android의 해당 장면 재시험은 수행하지 않았습니다.

[원인·검증 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/v0.86/docs/SHOP-UI-FIX.md)

![기부·대여료](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/shop-seca-v086.png)
![예금·인출·기부](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/shop-bank-v086.png)
![일반 상점 금액 표시](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/shop-money-v086.png)

일본판 원본에 새 패처를 적용한 뒤 게임을 완전히 종료하고 새 이미지로 부팅하세요. 일반 게임 세이브는 계속 사용할 수 있습니다. 이전 중간 저장 상태(savestate)는 이전 실행 파일·글자판을 되살릴 수 있습니다.

## 받는 파일

1. **게임 패치:** `Rent-A-Hero-No1-Kr-Patcher-v0.86.exe`를 Windows에서 실행하고 일본판 원본을 선택합니다. Python이나 별도 차분 파일 없이 사용합니다.
2. **Android 실행:** `hakuX-Integrated-QA2-RentHero-20261202.apk`를 설치합니다. 기존 DVD 인증 재시도 후 종료 문제를 수정한 비공식 QA2입니다.
3. **APK 대응 소스:** `hakuX-Integrated-QA2-RentHero-source-20261202.zip`.
4. **개발자용 차분:** `Rent-A-Hero-No1-Kr-patch-data-v0.86.zip`. EXE 사용자에게는 별도 다운로드가 필요 없습니다.
5. **검증:** `SHA256SUMS.txt`.

[패치·설치 설명](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/tree/v0.86#패치-방법) · [개조 APK 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/v0.86/emulator/README-KO.md)

## 스크린샷

![한글 이름 입력](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/name-entry.png)
![한국어 대사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/dialogue.png)
![메일](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/seca-mail.png)
![저장과 불러오기](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/seca-save-load.png)
![하단 가사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.86/docs/screenshots/song-bottom.png)

SECA OS·하단 자막은 최신 PC 실행 화면이며, 이름 입력·도입부는 작업 중 실제 실행 화면입니다.

## 확인한 범위

배포 EXE로 원본 전체 ISO와 compact XISO에서 동일한 결과를 만들었으며, 파일1451개와 차분113개·최종 해시를 검증했습니다. 최신 UI는 PC에서 확인했고 APK는 이전 기기 부팅 기록과 이번 서명·코어·소스·회귀검사 결과를 함께 제공합니다.

전체 게임 완주·최신 Android 재시험·Xbox 실기 검수는 완료되지 않았습니다. 보존 지정 배경·소품과 일부 구형 문구·영상 내부의 일본어는 남아 있습니다. APK 자체 버전은 `1.3.0-integrated-qa2-rentfix`이며 게임 패치 v0.86과 별개입니다.

## SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| [Rent-A-Hero-No1-Kr-Patcher-v0.86.exe](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.86/Rent-A-Hero-No1-Kr-Patcher-v0.86.exe) | 121,414,098 | `91f2b1e67292aab2b0650b83be5cfcb86e4008469a9a176b0d7cce93496a9c8b` |
| [Rent-A-Hero-No1-Kr-patch-data-v0.86.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.86/Rent-A-Hero-No1-Kr-patch-data-v0.86.zip) | 109,677,185 | `1e292b4eebe3a1923e5bac6389cd8d8359159ae8833d7f56adf2eb7a35736b36` |
| [hakuX-Integrated-QA2-RentHero-20261202.apk](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.86/hakuX-Integrated-QA2-RentHero-20261202.apk) | 7,043,451 | `b58d5ad610e5395832014ea79c29ad150ef230343156a2f96fa1557f61a69c09` |
| [hakuX-Integrated-QA2-RentHero-source-20261202.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.86/hakuX-Integrated-QA2-RentHero-source-20261202.zip) | 44,158,013 | `c2295d7fbd0ba66f54090b9a56c0e39455f487b5b7a8593c178226370a6fd4e5` |

| 이미지 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| 일본판 원본 전체 ISO | 7,825,162,240 | `4fdc1663078327dbb045d48eb38022bc736e2fda4aadcbd4fcdb11f6bfe23047` |
| v0.86 패치 결과 XISO | 2,482,765,824 | `f3ece767b380bdf90cdb46a56016e3f9ce76472719d95c9a9143b4e5d15fc0be` |

원본 게임 이미지·BIOS·세이브·서명 개인 키는 포함하지 않습니다. hakuX의 전체 대응 소스·의존성·빌드 스크립트·라이선스는 첨부 소스 ZIP에 있습니다.
