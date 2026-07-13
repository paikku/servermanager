# Configuration Resolution Layer — 로컬 룰

## 책임 (제안서 6.3, 4.2)
`Version Profile + Site Configuration + Server Override = Effective Configuration`.
서버별 설정을 복제하지 않고 프로파일 계층으로 해석해 최종 수집 설정을 제공한다.

## 참조 자료 — 아래 두 가지만 사용한다
1. **전체 규율**: `/CLAUDE.md` + 제안서 `docs/factory-capability-os.md` §6.3, §4.2
2. **다른 레이어의 인터페이스**: `app/interfaces/*.py`
   (버전 정보는 `app/interfaces/discovery.py`의 `VersionResolution`으로만 수신)

다른 레이어 폴더의 소스코드는 열람·import 모두 금지.

## 구현 대상 계약
`app/interfaces/configuration.py` — `ConfigurationResolver`, `EffectiveConfiguration`,
`LogCollectionSpec`, `RetentionPolicy`.

## 이 레이어 고유 룰
- 해석 우선순위 고정: Profile → Site → Server Override. Override가 항상 마지막에 이긴다.
- **Override에는 적용 사유가 필수다.** 사유 없는 Override는 저장을 거부한다.
- Profile은 Revision으로 관리하고, Effective Configuration에는 사용한
  `profile_id` + `revision`을 반드시 포함한다 (재현 가능성).
- Retention은 로그 종류별 차등 정책이며 이 레이어가 값을 결정해 하위로 전달한다.
- 판별 실패 서버(`VERSION_UNKNOWN` 등)에는 Effective Configuration을 생성하지 않는다.
