![한국어 타이틀](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.851/docs/screenshots/title.png)

# 렌타 히어로 No.1 Xbox 한국어 패치 v0.851

일본판 원본 ISO/XISO에 적용하는 Windows EXE 패처와 Android용 개조 hakuX APK를 제공합니다.

- 시나리오·게임 문구·메일·주요 메뉴, 한글 자모 조합 이름 입력.
- `틈`·`이` 등의 오른쪽 획이 사라지던 글자 캐시 경계 오류 수정.
- SECA OS 메일·종료·업무·저장·불러오기5문구 수정, 진입/전환 자원4벌에 반영.
- 가사43개를 하단 중앙으로 배치.

## v0.851에서 고친 문제

‘예’ 오른쪽에 이전 그림이 남는 한글판 선택지 처리를 수정했습니다. 원본은3칸을 덮어쓰며 한글판은2칸만 쓰던 차이를 고쳤습니다. ‘고드’와 중복 문구를 포함한10개 선택지·160조건을 검사했습니다. 반각 공백·폰트·크기는 유지합니다.

XBE의 선택지 데이터와 섹션 검증 해시만71바이트 변경됐고, 다른1450개 파일 및 ISO 빈 영역은 v0.85와 같습니다. APK는 같은 QA2이므로 이번 문제 해결을 위한 에뮬레이터 재설치는 필요하지 않습니다.

[원인·검증 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/v0.851/docs/CHOICE-ATLAS-FIX.md)

![원본 코드 출력 비교](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.851/docs/screenshots/choice-atlas-v085-v0851.png)

v0.85 사용자는 일본판 원본에 새 패처를 적용해 만든 v0.851 게임 이미지를 사용하세요. 게임을 완전히 종료한 뒤 새 이미지로 부팅하고 일반 게임 세이브를 불러오세요. 이전 에뮬레이터 중간 저장 상태(savestate)는 이전 실행 파일·선택지 버퍼를 되살릴 수 있습니다. 기존 APK는 그대로 사용합니다.

## 받는 파일

1. **게임 패치:** `Rent-A-Hero-No1-Kr-Patcher-v0.851.exe`를 Windows에서 실행하고 일본판 원본을 선택합니다. Python이나 별도 차분 파일 없이 사용합니다.
2. **Android 실행:** `hakuX-Integrated-QA2-RentHero-20261202.apk`를 설치합니다. 기존 DVD 인증 재시도 후 종료 문제를 수정한 비공식 QA2입니다.
3. **APK 대응 소스:** `hakuX-Integrated-QA2-RentHero-source-20261202.zip`.
4. **개발자용 차분:** `Rent-A-Hero-No1-Kr-patch-data-v0.851.zip`. EXE 사용자에게는 별도 다운로드가 필요 없습니다.
5. **검증:** `SHA256SUMS.txt`.

[패치·설치 설명](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/tree/v0.851#패치-방법) · [개조 APK 상세](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/blob/v0.851/emulator/README-KO.md)

## 스크린샷

![한글 이름 입력](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.851/docs/screenshots/name-entry.png)
![한국어 대사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.851/docs/screenshots/dialogue.png)
![메일](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.851/docs/screenshots/seca-mail.png)
![저장과 불러오기](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.851/docs/screenshots/seca-save-load.png)
![하단 가사](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/raw/v0.851/docs/screenshots/song-bottom.png)

SECA OS·하단 자막은 최신 PC 실행 화면이며, 이름 입력·도입부는 작업 중 실제 실행 화면입니다.

## 확인한 범위

배포 EXE로 원본 전체 ISO와 compact XISO에서 동일한 결과를 만들었으며, 파일1451개와 차분111개·최종 해시를 검증했습니다. 최신 UI는 PC에서 확인했고 APK는 이전 기기 부팅 기록과 이번 서명·코어·소스·회귀검사 결과를 함께 제공합니다.

전체 게임 완주·최신 Android 재시험·Xbox 실기 검수는 완료되지 않았습니다. 보존 지정 배경·소품과 일부 구형 문구·영상 내부의 일본어는 남아 있습니다. APK 자체 버전은 `1.3.0-integrated-qa2-rentfix`이며 게임 패치 v0.851와 별개입니다.

## SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| [Rent-A-Hero-No1-Kr-Patcher-v0.851.exe](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.851/Rent-A-Hero-No1-Kr-Patcher-v0.851.exe) | 121,408,850 | `ffd528cce91183fa661d1db113414c9af7091d3caa592b48f8be296f9bf23a01` |
| [Rent-A-Hero-No1-Kr-patch-data-v0.851.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.851/Rent-A-Hero-No1-Kr-patch-data-v0.851.zip) | 109,672,309 | `ed4a932abeeb123056cfa4044cc07b9d97cbafe1f1b68bdf469cb37b1d15b8d0` |
| [hakuX-Integrated-QA2-RentHero-20261202.apk](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.851/hakuX-Integrated-QA2-RentHero-20261202.apk) | 7,043,451 | `b58d5ad610e5395832014ea79c29ad150ef230343156a2f96fa1557f61a69c09` |
| [hakuX-Integrated-QA2-RentHero-source-20261202.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.851/hakuX-Integrated-QA2-RentHero-source-20261202.zip) | 44,158,013 | `c2295d7fbd0ba66f54090b9a56c0e39455f487b5b7a8593c178226370a6fd4e5` |

| 이미지 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| 일본판 원본 전체 ISO | 7,825,162,240 | `4fdc1663078327dbb045d48eb38022bc736e2fda4aadcbd4fcdb11f6bfe23047` |
| v0.851 패치 결과 XISO | 2,482,765,824 | `b837cc23dbf9301b37d0394736c4f99a2faf4e5660372a78d442d8fae8ebef55` |

원본 게임 이미지·BIOS·세이브·서명 개인 키는 포함하지 않습니다. hakuX의 전체 대응 소스·의존성·빌드 스크립트·라이선스는 첨부 소스 ZIP에 있습니다.
