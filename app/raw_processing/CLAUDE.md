# Raw Storage & Processing Layer — 로컬 룰

## 책임 (제안서 6.6, 4.3)
원본(Raw Artifact) 불변 보존 + Parser Run 실행·이력 기록 + Lineage 관리 +
로그 종류별 Retention(hot/cold/delete) 집행.

## 참조 자료 — 아래 두 가지만 사용한다
1. **전체 규율**: `/CLAUDE.md` + 제안서 `docs/factory-capability-os.md` §6.6, §4.3, §8.3–8.4
2. **다른 레이어의 인터페이스**: `app/interfaces/*.py`

다른 레이어 폴더의 소스코드는 열람·import 모두 금지.

## 구현 대상 계약
`app/interfaces/raw_processing.py` — `RawArtifactStore`, `ParserExecutor`,
`RawArtifact`, `ParserRun`.

## 이 레이어 고유 룰
- **원본은 불변이다.** 저장 후 내용 수정 API를 만들지 않는다. 삭제는 Retention
  정책 집행으로만 가능하다 (임의 삭제 API 금지).
- 불변 ≠ 무한 보존: 보존기간은 상위에서 전달된 `RetentionPolicy`를 따르고,
  티어 이동(HOT→COLD→ARCHIVED)과 만료 삭제를 이 레이어가 집행한다.
- 모든 Parser Run은 `parser_id` + `parser_version` + 입출력 스키마 버전을 기록한다.
  같은 원본을 새 파서로 재처리(backfill)할 수 있어야 한다.
- 파서는 독립 배포 가능해야 한다 — 파서 코드와 플랫폼 코드의 결합 최소화.
- 원본 읽기(`read`)는 감사 대상이다. 접근 기록을 남길 수 있는 구조로 설계한다
  (보안 상세는 의도적 후행 — 제안서 5장 note).
- Checksum 불일치 원본은 STORED로 승격하지 않는다.
