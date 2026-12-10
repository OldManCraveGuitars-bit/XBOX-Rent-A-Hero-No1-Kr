# v0.88 SHA-256

파일 이름 변경은 해시에 영향을 주지 않습니다. `SHA256SUMS.txt`는 릴리스에 첨부한4개 파일의 실제 바이트에서 계산했습니다.

| 배포 파일 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| [Rent-A-Hero-No1-Kr-Patcher-v0.88.exe](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.88/Rent-A-Hero-No1-Kr-Patcher-v0.88.exe) | 121,417,486 | `253a279adf0d0bd1f8ff8ae4d2938fe469b9b8e3c593fdcd6deb75dece55acc0` |
| [Rent-A-Hero-No1-Kr-patch-data-v0.88.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.88/Rent-A-Hero-No1-Kr-patch-data-v0.88.zip) | 109,681,796 | `66f5827a4101fd2d21d3259059528e476f57e267945cc2ecfb2baff5a5480870` |
| [hakuX-Integrated-QA2-RentHero-20261202.apk](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.88/hakuX-Integrated-QA2-RentHero-20261202.apk) | 7,043,451 | `b58d5ad610e5395832014ea79c29ad150ef230343156a2f96fa1557f61a69c09` |
| [hakuX-Integrated-QA2-RentHero-source-20261202.zip](https://github.com/OldManCraveGuitars-bit/XBOX-Rent-A-Hero-No1-Kr/releases/download/v0.88/hakuX-Integrated-QA2-RentHero-source-20261202.zip) | 44,158,013 | `c2295d7fbd0ba66f54090b9a56c0e39455f487b5b7a8593c178226370a6fd4e5` |

| 게임 이미지 — 원본은 직접 준비 | 크기(bytes) | SHA-256 |
| --- | ---: | --- |
| 일본판 원본 전체 ISO | 7,825,162,240 | `4fdc1663078327dbb045d48eb38022bc736e2fda4aadcbd4fcdb11f6bfe23047` |
| v0.88 패치 결과 XISO | 2,482,765,824 | `806bc4b9a2d468b0a6652c103b2ed25479a9620a79da47b37ffbf14e59fa641f` |

검증용으로 재구성한 일본판 compact XISO의 SHA-256은 `e739a3e23e4c91323541bbdc302f1f76baa678525c00134c2fb5be0af1af6dc7`입니다. compact 이미지의 컨테이너 레이아웃에 따라 전체 해시는 달라질 수 있으며, 패처는 내부1451파일의 경로·크기·SHA-256으로 원본을 확인합니다. 이미 한글 패치를 적용한 이미지는 입력으로 사용하지 않습니다.

APK 내부 `libhakuxcore.so`: `6d63948f6be87d6e997ff9f83b179a3de8b64a96cc9aad08ec5df4a975ff05da`.

Windows PowerShell에서 확인:

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\Rent-A-Hero-No1-Kr-Patcher-v0.88.exe'
```
