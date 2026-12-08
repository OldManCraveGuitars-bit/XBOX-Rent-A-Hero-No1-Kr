![한국어 타이틀](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/title.png)

# 렌타 히어로 No.1 Xbox 한국어 패치 v0.861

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

일본판 원본에 새 패처를 적용하고 게임을 완전히 종료한 뒤 일반 게임 세이브로 이어가세요. 이전 중간 저장 상태(savestate)는 이전 메뉴 모델을 되살릴 수 있습니다. APK는 같은 QA2이며 다시 설치할 필요가 없습니다. 이번 수정의 Android 해당 장면 재시험은 수행하지 않았습니다.

## 받는 파일

1. **게임 패치:** `Rent-A-Hero-No1-Kr-Patcher-v0.861.exe`를 Windows에서 실행하고 일본판 원본을 선택합니다. Python이나 별도 차분 파일 없이 사용합니다.
2. **Android 실행:** `hakuX-Integrated-QA2-RentHero-20261202.apk`를 설치합니다. 기존 DVD 인증 재시도 후 종료 문제를 수정한 비공식 QA2입니다.
3. **APK 대응 소스:** `hakuX-Integrated-QA2-RentHero-source-20261202.zip`.
4. **개발자용 차분:** `Rent-A-Hero-No1-Kr-patch-data-v0.861.zip`. EXE 사용자에게는 별도 다운로드가 필요 없습니다.
5. **검증:** `SHA256SUMS.txt`.

[패치·설치 설명](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/tree/v0.861#패치-방법) · [개조 APK 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/v0.861/emulator/README-KO.md)

## 스크린샷

![한글 이름 입력](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/name-entry.png)
![한국어 대사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/dialogue.png)
![메일](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/seca-mail.png)
![저장과 불러오기](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/seca-save-load.png)
![하단 가사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.861/docs/screenshots/song-bottom.png)

SECA OS·하단 자막은 최신 PC 실행 화면이며, 이름 입력·도입부는 작업 중 실제 실행 화면입니다.

## 확인한 범위

배포 EXE로 원본 전체 ISO와 compact XISO에서 동일한 결과를 만들었으며, 파일1451개와 차분113개·최종 해시를 검증했습니다. 최신 UI는 PC에서 확인했고 APK는 이전 기기 부팅 기록과 이번 서명·코어·소스·회귀검사 결과를 함께 제공합니다.

전체 게임 완주·최신 Android 재시험·Xbox 실기 검수는 완료되지 않았습니다. 보존 지정 배경·소품과 일부 구형 문구·영상 내부의 일본어는 남아 있습니다. APK 자체 버전은 `1.3.0-integrated-qa2-rentfix`이며 게임 패치 v0.861과 별개입니다.

## SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| [Rent-A-Hero-No1-Kr-Patcher-v0.861.exe](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.861/Rent-A-Hero-No1-Kr-Patcher-v0.861.exe) | 121,413,911 | `db6e8a29ad46d277dd410a7ac4830f244ddb5846b3f7d6d9ca31fcc5936feb3e` |
| [Rent-A-Hero-No1-Kr-patch-data-v0.861.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.861/Rent-A-Hero-No1-Kr-patch-data-v0.861.zip) | 109,677,178 | `be6d038e73f83ceca8cbe4b8c134b51c512289ffd2b8db4bfdb414411e5b338e` |
| [hakuX-Integrated-QA2-RentHero-20261202.apk](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.861/hakuX-Integrated-QA2-RentHero-20261202.apk) | 7,043,451 | `b58d5ad610e5395832014ea79c29ad150ef230343156a2f96fa1557f61a69c09` |
| [hakuX-Integrated-QA2-RentHero-source-20261202.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.861/hakuX-Integrated-QA2-RentHero-source-20261202.zip) | 44,158,013 | `c2295d7fbd0ba66f54090b9a56c0e39455f487b5b7a8593c178226370a6fd4e5` |

| 이미지 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| 일본판 원본 전체 ISO | 7,825,162,240 | `4fdc1663078327dbb045d48eb38022bc736e2fda4aadcbd4fcdb11f6bfe23047` |
| v0.861 패치 결과 XISO | 2,482,765,824 | `2f6fbaa987c19ed64c8d9d7228d0aebaba660fc51aef1e5780086c551687ab82` |

원본 게임 이미지·BIOS·세이브·서명 개인 키는 포함하지 않습니다. hakuX의 전체 대응 소스·의존성·빌드 스크립트·라이선스는 첨부 소스 ZIP에 있습니다.
