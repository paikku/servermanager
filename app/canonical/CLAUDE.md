# Canonical Data & Capability Layer — 로컬 룰

## 책임 (제안서 6.4, 4.4, 4.5)
물리 경로·포맷을 논리 로그(Logical Log)로 추상화하고, 표준 이벤트(Canonical
Event) 검색과 Capability(`server.*`)를 상위 소비자에게 제공한다.

## 참조 자료 — 아래 두 가지만 사용한다
1. **전체 규율**: `/CLAUDE.md` + 제안서 `docs/factory-capability-os.md` §6.4, §4.4–4.5, §8.5
2. **다른 레이어의 인터페이스**: `app/interfaces/*.py`
   (원본·파서 이력은 `raw_processing.py` 계약으로만 접근)

다른 레이어 폴더의 소스코드는 열람·import 모두 금지.

## 구현 대상 계약
`app/interfaces/canonical.py` — `CanonicalEventSearch`, `CapabilityInvoker`,
`CanonicalEvent`, `EventQuery`.

## 이 레이어 고유 룰
- **소비자에게 물리 경로·버전별 차이를 절대 노출하지 않는다.** 조회 단위는 항상
  논리 로그(`LogicalLogType`)다.
- Canonical 스키마는 버전 명시 필수(`canonical-*-v N`). 변경은 additive-only
  하위호환을 기본으로 한다 (스키마 거버넌스 상세는 P1-④ 논의 중 — 확정 전까지
  breaking change 금지).
- 모든 Canonical Event는 Lineage 필수: `artifact_id` + `parser_run_id` +
  `source_record_number` 없이 이벤트를 생성하지 않는다.
- 시간 3종(event_time / observed_time / ingested_time)을 구분해 기록한다.
- Capability는 UI·API·자동화·AI가 동일한 것을 사용한다 — 호출자별 전용 로직 금지.
