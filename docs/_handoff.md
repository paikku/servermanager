# 작업 핸드오프 (내일 이어서 · 재시작 시 삭제)

> 이 파일은 세션 연속성을 위한 임시 메모다. **내일 재시작하면서 삭제**한다.
> 브랜치: `claude/listening-writing-session-g9x511`

## 지금까지 한 일

- Factory Capability OS 제안서 원문을 `docs/factory-capability-os.md`(v1 베이스라인)으로 저장
- 리뷰 피드백을 우선순위(P1/P2/P3)로 정리
- "섹션별로 같이" 방식으로 P1 항목을 하나씩 반영 중
- 거시 아키텍처를 HTML 다이어그램으로 시각화 → `docs/factory-capability-os-architecture.html`
  (발행 아티팩트: https://claude.ai/code/artifact/7bf926e1-e9db-455e-b23d-ab34cae30b69 )

## 확정된 결정 (문서 반영 완료)

| 항목 | 결정 | 반영 위치 |
|---|---|---|
| Transport | **FTP + 내부 DB** 1차 지원, 나머지(SFTP/SMB/OPC-UA/REST)는 확장 계획 | 6.1, 5장 다이어그램 |
| 보안·접근통제 | **아키텍처 확정 후** 상세화 (의도적 후행) — 지금은 deferred 마커만 | 5장 끝 note |
| 원본 보존 | **로그종류별 차등 + 삭제 허용** (hot/cold/delete), 실제 값은 추후 | 4.3, 6.3, 8.2, 8.3 |

## 진행 중 / 다음 할 일

### P1 남은 항목
- **P1-④ Canonical 스키마 거버넌스** — 제안까지 함(Additive-only 하위호환, schema 버전/owner 명시, Parser↔Schema 분리). **아직 문서 미반영.**
  - 미결정: ① Additive-only를 기본 원칙(4.6)으로 못박을지 확정, ② `owner`를 실제 팀명 vs 역할 placeholder(`platform-data`)로 둘지
- **P1-⑤ 플랫폼 SPOF / HA·DR** — 아직 논의 안 함. 플랫폼 장애 = 전사 수집 중단 위험. 위험(13) 섹션에 추가 필요.

### 거시 시각화 다음 후보 (사용자가 "거시 먼저" 요청)
- 데이터 흐름도 (한 건이 Server→Raw→Parser Run→Canonical→App 흐르는 시퀀스)
- Control/Data Plane 분리도 (거대화 방지 관점)
- 로드맵 4-Phase 타임라인
- 8단 스택 다이어그램 추가 다듬기

### P2 (리뷰노트로만 보관, 본문 미반영)
Gap 탐지 일급화 · Append vs Rotate 로그 · 시간 신뢰도 정책 · 데이터 품질 규칙 · Parser 라이프사이클/backfill · 버전 재판별(drift) · 기존 앱 마이그레이션 경로

### P3 문서 정리 (미착수)
용어집 · Executive Summary · 가정/제약 · Non-Goals 분리 · 페르소나 · 표기 일관성(camel/snake)

## 커밋 로그 요약
- baseline v1 → transport adapter → security deferral → retention/lifecycle → architecture html
