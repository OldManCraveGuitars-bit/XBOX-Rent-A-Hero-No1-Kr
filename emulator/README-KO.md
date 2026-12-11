# Android용 개조 hakuX APK

이 릴리스에 첨부한 APK는 **hakuX v1.3.0 기반 비공식 Integrated QA2**입니다. 게임 패치 버전은 v1.1이며, APK 자체 버전은 `1.3.0-integrated-qa2-rentfix` / versionCode `11`입니다.

| 항목 | 내용 |
| --- | --- |
| 파일 | `hakuX-Integrated-QA2-RentHero-20261202.apk` |
| 앱 표시 이름 | hakuX Integrated QA2 |
| 패키지 | `com.rfandango.haku_x.integratedqa` |
| 대상 | ARM64 Android, Vulkan 지원 GPU |
| 기반 소스 | hakuX v1.3.0 / `a90f01ee4629977b36a76175cbd781d383056293` |
| 서명 | 로컬 QA2 서명, APK Signature Scheme v3 검증 |

## 렌타 히어로 수정 내용

기존 hakuX에서 게임 파일과 실행 파일을 읽은 다음 DVD 인증을 다섯 번 재시도하고 대시보드로 돌아가는 문제가 있었습니다. ISO 기반 가상 드라이브가 실제 DVD 드라이브의 보안 섹터를 제공하지 못해 발생한 종료입니다.

수정판은 XBE를 메모리로 읽을 때 인증서의 크기·주소 범위·DVD 매체 비트를 검사하고, 선택적인 실행 중 DVD 인증 요청 플래그의 **비트 0만 해제**합니다. 다른 플래그·지역·매체 마스크·키는 유지합니다. 원본 ISO와 디스크 안의 XBE 파일에는 쓰지 않습니다.

이 처리는 DVD 명령 전체를 구현한 것이 아닌 디스크 이미지 실행을 위한 호환 처리입니다. 개발용 환경 변수 `NC_DVD_SECURITY_CHECK=1`로 기존 요청을 유지해 비교할 수 있습니다. 구현은 [rentfix.patch](rentfix.patch), 전체 대응 소스와 빌드 방법은 릴리스의 소스 ZIP에 있습니다.

QA1의 다음 수정도 유지합니다.

- 령 2: 겹치는 렌더 타깃의 영역별 최신 쓰기 판정.
- 귀무자: D24S8 배경 깊이의 부분 복사를 Vulkan 깊이 이미지에도 반영.
- 스파이크아웃: XBE 구역 처리 한도를 256개에서 512개로 확대.

## 설치와 실행

1. 현재 v1.1 릴리스에서 APK를 Android 기기로 내려받아 설치합니다.
2. 앱을 실행하고 게임 폴더 접근 권한을 지정합니다.
3. Windows 패처로 만든 `Rent-A-Hero-No1-KO-v1.1.xiso.iso`를 기기로 복사한 뒤 해당 게임 폴더에서 실행합니다.
4. GPU와 기기에 맞는 그래픽 드라이버·해상도 설정을 사용합니다. 이 APK에는 스파이크아웃 전용판의 Turnip R8 자동 설치 기능을 추가하지 않았습니다.

공식 hakuX와 기존 QA1(`com.rfandango.haku_x.ffiiqa`)은 별도 앱으로 유지되며 설정·세이브 경로도 분리됩니다. 동일 서명의 기존 QA2 설치본에는 업데이트로 적용할 수 있습니다. 다른 서명 때문에 업데이트가 거부되면 기존 세이브를 먼저 보관한 뒤 설치 구성을 확인하세요.

## 확인한 범위

- 기존 기록에서 Retroid Pocket Nova / Android 13 / Adreno 740으로 이전 즉시 종료 지점을 통과해 타이틀·메뉴에 도달했고 사용자가 동작을 확인했습니다.
- 이번 배포 준비에서 APK 서명 v3, 네이티브 코어 해시와 대응 소스를 다시 검사했습니다.
- XBE 파서·512개 구역 한도, 령 2 영역 쓰기 회귀검사, DVD 인증서의 경계·플래그 보존 검사를 다시 실행했습니다.
- v1.1의 기반 r8을 사용자가 노바에서 엔딩까지 플레이했다고 확인했습니다. APK 자체는 같은 QA2이며 배포 바이트가 이전 서명 검증본과 일치하는 것을 다시 확인했습니다. Xbox 본체 직접 검증은 수행하지 않았습니다.

이 APK는 2026-12-02 QA2 빌드를 그대로 첨부합니다. 공식 후속 hakuX 버전과의 성능·호환성 비교 결과는 아닙니다.

## 소스·라이선스

- 원본: [rfandango/hakuX v1.3.0](https://github.com/rfandango/hakuX/tree/v1.3.0)
- 대응 소스: 릴리스의 `hakuX-Integrated-QA2-RentHero-source-20261202.zip`.
- QA2 빌드 절차: 소스 ZIP의 `BUILD.txt`, 저장소의 [기존 빌드 메모](BUILD-UPSTREAM.txt).
- GPL-3.0-or-later 및 구성 요소별 라이선스: 소스 ZIP의 `COPYING`, `LICENSE`, `licenses/`와 의존성별 라이선스.
- APK·소스·코어 SHA-256: [해시 목록](../docs/HASHES.md).

게임 이미지, 사용자 세이브·설정, 서명 개인 키는 배포에 포함하지 않습니다.
