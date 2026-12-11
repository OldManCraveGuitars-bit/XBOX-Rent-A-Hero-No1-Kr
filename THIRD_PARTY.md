# 소스와 라이선스

- `patcher/engine.py`, `patcher/patcher.py`는 같은 제작자의 [스파이크아웃 한국어 패처](https://github.com/OldManCraveGuitars-bit/XBOX-Spikeout-Battle-Street-Kr)를 이 게임의 파일 수·레이아웃에 맞춰 수정한 MIT 코드입니다. 이 저장소의 MIT 라이선스는 자체 패처·배포 코드에 적용됩니다.
- 패치 데이터는 보유한 일본판 게임에 적용하는 차분입니다. SEGA 및 원 권리자의 게임 데이터·음원·이미지·상표에 대한 권리를 부여하는 라이선스가 아닙니다. 원본 게임 이미지는 제공하지 않습니다.
- 한국어 글꼴: Google Noto Sans KR, Noto Serif KR, Nanum Gothic, Nanum Brush Script. 각 OFL 전문은 `licenses/`에 있습니다.
- 개조 hakuX APK는 GPL-3.0-or-later 및 구성 요소별 라이선스에 따라 별도 제공됩니다. 해당 APK의 전체 대응 소스·실제 네이티브 의존성·빌드 스크립트·라이선스는 릴리스의 소스 ZIP에 있습니다. 저장소 루트의 MIT를 에뮬레이터에 적용하지 않습니다.
- Python 런타임과 PyInstaller로 Windows 패처 EXE를 만듭니다. 소스 빌드 의존성은 `requirements-build.txt`에 있습니다.

에뮬레이터 원본: [rfandango/hakuX](https://github.com/rfandango/hakuX).

- 게임 내 폰트 압축 해제에 Mark Adler의 puff 2.3을 사용합니다. 원본 라이선스는 [licenses/puff.txt](licenses/puff.txt), 수정 표시를 포함한 소스는 `runtime/retail_codec/`에 있습니다.
