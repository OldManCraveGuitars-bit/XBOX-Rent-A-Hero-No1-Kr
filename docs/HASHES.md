# 비공식 한글패치 v1.1 SHA-256

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| [Rent-A-Hero-No1-Kr-Patcher-v1.1.exe](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/Rent-A-Hero-No1-Kr-Patcher-v1.1.exe) | 121,623,132 | `fad0c4a44e5c1ec53f6e4c935f28093f672ecae4eea634d4f5059546b26acda6` |
| [Rent-A-Hero-No1-Kr-patch-data-v1.1.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/Rent-A-Hero-No1-Kr-patch-data-v1.1.zip) | 109,885,631 | `1fff90e1cd97ea9d0868b17e3439edd016f8098a19bff391ef5b0c5aaef13264` |
| [hakuX-Integrated-QA2-RentHero-20261202.apk](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/hakuX-Integrated-QA2-RentHero-20261202.apk) | 7,043,451 | `b58d5ad610e5395832014ea79c29ad150ef230343156a2f96fa1557f61a69c09` |
| [hakuX-Integrated-QA2-RentHero-source-20261202.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v1.1/hakuX-Integrated-QA2-RentHero-source-20261202.zip) | 44,158,013 | `c2295d7fbd0ba66f54090b9a56c0e39455f487b5b7a8593c178226370a6fd4e5` |

| 게임 이미지 — 원본은 직접 준비 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| 일본판 원본 전체 ISO | 7,825,162,240 | `4fdc1663078327dbb045d48eb38022bc736e2fda4aadcbd4fcdb11f6bfe23047` |
| v1.1 패치 결과 XISO | 2,483,879,936 | `f598be15d49dad59825af113f10e80c8ca3bec76072eac0d659bf666c57c5bb8` |

compact 원본은 내부 파일 1,451개의 경로·크기·SHA-256으로 확인합니다.
이미 한글화된 이미지에는 적용하지 않습니다. 컨테이너 모양이 달라도 지원하는
일본판 원본이면 패치 결과 전체 해시는 위 값과 같습니다.

검증에 사용한 r8의 전체 ISO 해시는 `eec0e163fc6246ae3fd852624c95adf59d74094883ffb285a6e35b374cc7ed0c`입니다.
v1.1은 그 이미지의 게임 파일 1,452개를 그대로 보존하고, 파일 사이 미사용
영역의 구형 실행파일 잔재만 0으로 정리했으므로 전체 ISO 해시는 달라집니다.
실행 파일·글리프·시나리오·음원·영상·모델 데이터는 r8과 같습니다.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\Rent-A-Hero-No1-Kr-Patcher-v1.1.exe'
```
