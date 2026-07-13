# Collection Runtime Layer — 로컬 룰

## 책임 (제안서 6.5)
Effective Configuration을 그대로 실행: 스케줄 → 탐색 → 완료 판정 → 다운로드 →
Checksum → 원본 저장 위임. 재시도·오류 분류·수동 재처리 포함.

## 참조 자료 — 아래 두 가지만 사용한다
1. **전체 규율**: `/CLAUDE.md` + 제안서 `docs/factory-capability-os.md` §6.5, §13.3
2. **다른 레이어의 인터페이스**: `app/interfaces/*.py`
   - 설정: `configuration.py`의 `EffectiveConfiguration`
   - 전송: `connection.py`의 `TransportAdapter`
   - 저장: `raw_processing.py`의 `RawArtifactStore`

다른 레이어 폴더의 소스코드는 열람·import 모두 금지.

## 구현 대상 계약
`app/interfaces/collection.py` — `CollectionRuntime`, `CollectionResult`.

## 이 레이어 고유 룰
- **Effective Configuration에 없는 것은 수집하지 않는다.** 경로·패턴을 코드에 하드코딩 금지.
- 다운로드 전 파일 완료 판정 필수 (크기 안정화 / 완료 Marker / 임시 확장자 /
  수정 시각 기준 — 제안서 13.3). 생성 중 파일 수집은 설계 위반.
- 중복 수집 방지: 동일 원본(경로+파일명+checksum) 재수집 시 저장하지 않고 SKIPPED 처리.
- 모든 실패는 `ErrorCategory`로 분류해 기록한다. 분류 불가능한 실패를 만들지 않는다.
- 수집은 멱등해야 한다 — 같은 입력으로 재실행해도 중복 Artifact가 생기지 않는다.
- 파싱을 직접 수행하지 않는다 (Raw Storage & Processing 소관).
