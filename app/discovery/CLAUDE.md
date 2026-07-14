# Discovery & Version Resolution Layer — 로컬 룰

## 책임 (제안서 6.2)
서버 접속 후 제한된 범위 탐색으로 서버군·소프트웨어 버전을 판별하고,
근거(resolution_source)와 확신도(confidence)를 함께 기록한다.

## 참조 자료 — 아래 두 가지만 사용한다
1. **전체 규율**: `/CLAUDE.md` + 제안서 `docs/factory-capability-os.md` §6.2
2. **다른 레이어의 인터페이스**: `app/interfaces/*.py`
   (서버 접근은 `app/interfaces/connection.py`의 `TransportAdapter`로만)

다른 레이어 폴더의 소스코드는 열람·import 모두 금지.

## 구현 대상 계약
`app/interfaces/discovery.py` — `VersionResolver`, `VersionResolution`, `ResolutionStatus`.

## 이 레이어 고유 룰
- **임의 추정 금지.** 판별 실패는 반드시 `VERSION_UNKNOWN` / `UNSUPPORTED` /
  `MANUAL_REVIEW_REQUIRED`로 반환하고, 기본 프로파일을 임의 적용하지 않는다.
- 판별 결과에는 근거를 반드시 남긴다 (버전 파일, 디렉터리 fingerprint 등).
- 탐색 범위는 버전 판별에 필요한 최소한으로 제한한다 (전체 서버 스캔 금지).
- Confidence는 계산 방식이 재현 가능해야 한다 (판별 로직 버전과 함께 관리).
