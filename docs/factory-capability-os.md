# Factory Capability OS 제안서

## 1. 제안 개요

현재 서버 환경은 제조사 의존성, 버전별 차이, 다수의 전용 소프트웨어, 조직별 로컬 애플리케이션 난립으로 인해 운영 복잡도가 지속적으로 증가하고 있다.

Factory Capability OS는 이러한 문제를 단순히 하나의 통합 애플리케이션으로 해결하지 않는다.

대신 서버의 연결 방식, 버전 정보, 로그 위치, 파일 형식, 수집 규칙, 파서, 표준 데이터 모델을 중앙에서 관리하고, 이를 여러 애플리케이션과 AI가 재사용할 수 있도록 제공하는 공통 플랫폼을 구축한다.

핵심 방향은 다음과 같다.

> 서버별로 흩어진 연결 지식과 로그 처리 지식을 플랫폼 자산으로 전환하고, 애플리케이션과 AI가 이를 공통 Capability로 재사용하도록 한다.

---

## 2. 현재 문제

### 2.1 제조사 의존성

각 서버는 제조사별 전용 연결 방식, 파일 구조, 로그 포맷, 관리 소프트웨어를 사용한다.

이로 인해 다음 문제가 발생한다.

- 제조사 전용 소프트웨어에 대한 의존
- 업그레이드 비용 증가
- 버전 종료 시 대응 어려움
- 내부 운영 조직의 독립적인 문제 분석 한계
- 제조사 변경 또는 서버 교체 시 기존 애플리케이션 재개발

### 2.2 전용 소프트웨어 난립

제조사에서 서버 운영을 위해 여러 소프트웨어를 제공하지만, 다음 항목이 체계적으로 관리되지 않는다.

- 설치 위치
- 적용 서버
- 소프트웨어 버전
- 사용자
- 운영 담당자
- 라이선스 비용
- 지원 종료 시점
- 대체 가능 여부

### 2.3 조직별 로컬 애플리케이션 증가

각 조직은 필요한 데이터를 직접 가져오기 위해 별도의 애플리케이션을 개발한다.

```text
Application A → 서버 접속 → 파일 검색 → 파싱
Application B → 서버 접속 → 파일 검색 → 파싱
Application C → 서버 접속 → 파일 검색 → 파싱
```

동일한 기능이 여러 번 개발되며 다음 문제가 반복된다.

- 서버 접속 로직 중복
- 버전별 경로 예외 처리 중복
- 파서 중복 개발
- 운영 담당자 부재
- 보안 정책 불일치
- 장애 분석 어려움
- 애플리케이션 폐기 불가

### 2.4 통합 애플리케이션의 한계

모든 기능을 하나의 통합 애플리케이션으로 모으면 초기에는 관리가 쉬워 보일 수 있다.

그러나 시간이 지나면 다음 문제가 발생한다.

- 모든 요구사항이 통합 애플리케이션에 집중
- 릴리스 주기 지연
- 조직별 예외 로직 누적
- 기술 스택 변경 어려움
- 새로운 로컬 애플리케이션 재발생
- 단일 거대 레거시 시스템화

따라서 통합 대상은 화면이 아니라 다음 공통 기반이어야 한다.

```text
연결
버전 판별
경로 해석
파일 수집
원본 저장
파싱
표준화
권한
감사
운영 상태
```

---

## 3. 제안 방향

Factory Capability OS는 서버와 애플리케이션 사이에 공통 플랫폼 계층을 제공한다.

```text
서버
  ↓
Connection / Discovery / Version Resolution
  ↓
Collection Profile
  ↓
Logical Log
  ↓
Collection / Raw Storage / Parsing
  ↓
Canonical Data
  ↓
Application / API / AI
```

애플리케이션은 서버의 물리적인 FTP 경로와 버전별 파일 형식을 직접 알지 않는다.

애플리케이션은 다음과 같은 논리적인 데이터만 사용한다.

```text
Alarm Log
Process Log
Trace Log
Recipe Log
Configuration Log
Maintenance Log
```

---

## 4. 핵심 설계 원칙

### 4.1 애플리케이션보다 원천 파이프라인을 먼저 통제한다

플랫폼이 우선 관리해야 하는 것은 화면이 아니다.

```text
서버 연결
→ 버전 판별
→ 버전별 경로 선택
→ 파일 탐색
→ 파일 완료 판정
→ 다운로드
→ 무결성 검증
→ 원본 저장
→ 파싱
→ 표준화
```

이 파이프라인이 안정화되면 이후 애플리케이션은 해당 결과를 재사용할 수 있다.

### 4.2 서버별 설정을 직접 복제하지 않는다

서버별 설정은 다음 계층으로 관리한다.

```text
Server Family
  ↓
Server Version Profile
  ↓
Collection Profile Revision
  ↓
Server Override
  ↓
Effective Configuration
```

공통 설정은 프로파일에서 관리하고, 특정 서버만 다른 경우 Override를 적용한다.

### 4.3 원본과 해석 결과를 분리한다

원본 파일은 변경하지 않고 보존한다.

```text
Raw Artifact
  ↓
Parser Run
  ↓
Canonical Event
```

파서가 변경되더라도 동일한 원본을 다시 처리할 수 있어야 한다.

단, 원본이 불변이라는 것과 무한 보존은 다르다. 원본은 수정하지 않되, 보존기간은 로그 종류별 정책(Retention)으로 관리하고 오래된 원본은 저비용 티어로 이동하거나 삭제한다. 로그마다 가치와 용량이 크게 다르므로(예: Trace/Binary 로그는 장비당 일 수 GB) 보존정책을 일괄이 아닌 로그 단위로 둔다.

### 4.4 버전별 물리 구조와 논리 로그를 분리한다

예를 들어 동일한 Alarm Log라도 버전별 경로가 다를 수 있다.

```text
Server Version 3.x
/history/alarm/*.log

Server Version 4.x
/log/alarm/{yyyyMMdd}/*.zip
```

애플리케이션은 이를 알 필요 없이 `ALARM`이라는 논리 로그만 요청한다.

### 4.5 플랫폼 기능을 교체 가능한 Capability로 제공한다

플랫폼은 다음 기능을 독립적인 Capability로 제공한다.

```text
server.connection.test
server.version.resolve
server.log.discover
server.log.collect
server.log.search
server.collection.retry
server.raw.download
server.profile.validate
```

UI, API, 자동화, AI는 동일한 Capability를 사용한다.

---

## 5. 전체 아키텍처

```text
┌──────────────────────────────────────────────────────────┐
│ Application & Consumer Layer                             │
│                                                          │
│ Management Web │ Search │ Monitoring │ API │ AI Agent    │
└────────────────────────────┬─────────────────────────────┘
                             │
┌────────────────────────────▼─────────────────────────────┐
│ Canonical Data & Capability Layer                        │
│                                                          │
│ Logical Log │ Canonical Event │ Search API │ Tool API    │
└────────────────────────────┬─────────────────────────────┘
                             │
┌────────────────────────────▼─────────────────────────────┐
│ Raw Storage & Processing Layer                           │
│                                                          │
│ Raw Artifact │ Parser Registry │ Parser Run │ Lineage    │
└────────────────────────────┬─────────────────────────────┘
                             │
┌────────────────────────────▼─────────────────────────────┐
│ Collection Runtime Layer                                 │
│                                                          │
│ Scheduler │ Discovery │ Completion Check │ Download      │
│ Integrity │ Retry │ Error Handling                        │
└────────────────────────────┬─────────────────────────────┘
                             │
┌────────────────────────────▼─────────────────────────────┐
│ Configuration Resolution Layer                           │
│                                                          │
│ Version Profile │ Collection Profile │ Server Override   │
│ Effective Configuration                                  │
└────────────────────────────┬─────────────────────────────┘
                             │
┌────────────────────────────▼─────────────────────────────┐
│ Discovery & Version Resolution Layer                     │
│                                                          │
│ Bootstrap Search │ Version File │ Header │ Fingerprint   │
└────────────────────────────┬─────────────────────────────┘
                             │
┌────────────────────────────▼─────────────────────────────┐
│ Connection Layer                                         │
│                                                          │
│ Host │ Port │ Credential │ Transport Adapter │ Connection Rule │
└────────────────────────────┬─────────────────────────────┘
                             │
                       Server Fleet
```

> **보안 및 접근통제 (크로스커팅 · 추후 상세화)**
> 자격증명 관리, 데이터 분류·접근등급, 망 분리 전제, 원본 접근 감사(Audit)는 모든 레이어에 걸치는 관심사다. 구체 방식은 아키텍처가 확정된 뒤 별도로 상세화한다. 여기서는 "미결이 아니라 의도적으로 후행 결정"임을 명시한다.

---

## 6. 레이어별 역할

### 6.1 Connection Layer

서버에 연결하기 위한 **전송 방식과 무관한 공통 정보**만 관리하고, 실제 전송은 교체 가능한 **Transport Adapter**에 위임한다.

이렇게 분리하면 상위 Discovery·Collection·Capability 계층은 원천이 FTP 파일 서버인지 DB인지 알 필요가 없다. 즉 특정 프로토콜에 종속되지 않는다.

**공통 연결 정보 (전송 방식 불문)**

- Host / Port
- Transport Type (아래 Adapter 중 하나)
- Credential Reference
- Timeout / Retry
- 동시 접속 제한
- Connection Rule (접속 시간대, 대역 제한 등)

전송 방식 고유 옵션(FTP의 Passive Mode 등)은 해당 Adapter의 내부 옵션으로만 존재하고, 공통 Connection 모델에는 노출하지 않는다.

**1차 지원 Transport Adapter**

| Adapter | 대상 | 수집 방식 |
|---|---|---|
| FTP / FTPS | 제조사 로그 서버 (파일) | 파일 목록 조회 → 완료 판정 → 다운로드 |
| DB | 플랫폼이 축적하는 내부 DB (레코드) | 쿼리 + 수집 커서 기반 증분 조회 |

FTP는 파일 단위, DB는 레코드 단위로 원천이 다르므로, Adapter는 아래 최소 인터페이스를 각 전송 방식에 맞게 구현한다.

```text
connect   서버/DB 연결
list      대상 후보 열거 (파일 목록 / 쿼리 결과 집합)
stat      대상 메타 조회 (수정시각·크기 / 커서·행수)
read      실제 수집 (파일 다운로드 / 레코드 배치 조회)
```

이 단계에서는 버전별 로그 경로를 알 필요가 없다.

> **확장 계획**
> SFTP, SMB / CIFS, Local·NAS Mount, OPC-UA / MQTT(실시간 스트림), REST API 등 추가 Transport Adapter는 이후 단계에서 고려한다. Adapter 인터페이스가 위와 같이 고정되어 있으므로, 신규 전송 방식은 상위 계층 변경 없이 Adapter 구현 추가만으로 확장할 수 있다.

### 6.2 Discovery & Version Resolution Layer

서버 접속 후 제한된 범위에서 버전 판별에 필요한 정보를 탐색한다.

판별 근거 예시는 다음과 같다.

- Version 파일
- FTP Banner
- 디렉터리 구조
- 파일명 패턴
- 파일 Header
- 설정 파일
- 서버 소프트웨어 정보

결과는 다음과 같이 관리한다.

```yaml
server_id: SERVER-001
server_family: SERVER-A
software_version: 4.0.3
confidence: 0.92
resolution_source:
  - /config/version.ini
  - directory_fingerprint_v4
```

버전 판별에 실패한 경우 임의의 프로파일을 적용하지 않는다.

```text
VERSION_UNKNOWN
UNSUPPORTED
MANUAL_REVIEW_REQUIRED
```

### 6.3 Configuration Resolution Layer

판별된 서버군과 버전을 기준으로 실제 수집 설정을 결정한다.

```text
Version Profile
+ Site Configuration
+ Server Override
= Effective Configuration
```

최종 설정에는 다음 정보가 포함된다.

- 로그 종류
- 원격 경로
- 파일명 패턴
- 수집 주기
- 파일 완료 판정
- Parser
- 예상 파일 생성 주기
- 재시도 정책
- 보존 정책 (로그 종류별 Retention)

### 6.4 Logical Log Layer

물리적인 파일 경로와 파일 포맷을 업무적인 논리 로그로 변환한다.

| Logical Log | Version 3.x | Version 4.x |
|---|---|---|
| Alarm Log | `/data/alarm/*.log` | `/history/alarm/*.zip` |
| Process Log | `/process/*.csv` | `/log/process/{date}/*.dat` |
| Trace Log | 미지원 | `/trace/*.bin` |
| Recipe Log | `/recipe/*.txt` | `/config/recipe/*.json` |

애플리케이션은 버전별 경로를 직접 사용하지 않는다.

### 6.5 Collection Runtime Layer

Effective Configuration을 기준으로 실제 수집을 수행한다.

```text
Scheduling
→ FTP Connection
→ File Listing
→ Candidate Detection
→ Completion Check
→ Download
→ Checksum
→ Raw Storage
→ Parsing
```

주요 기능은 다음과 같다.

- 서버별 수집 스케줄
- 신규 파일 탐색
- 파일 생성 완료 확인
- 중복 수집 방지
- 재시도
- 오류 분류
- 수집 중지
- 수동 재처리

### 6.6 Raw Storage & Processing Layer

수집한 파일의 원본을 보존하고 Parser를 통해 표준 데이터로 변환한다.

```text
Raw Artifact
  ├─ Original File
  ├─ Source Metadata
  ├─ Checksum
  ├─ Collection Profile Revision
  └─ Collection Time

Parser Run
  ├─ Parser ID
  ├─ Parser Version
  ├─ Input Schema
  ├─ Output Schema
  ├─ Success Records
  └─ Error Records
```

### 6.7 Application & Consumer Layer

상위 애플리케이션은 표준 API와 논리 로그를 사용한다.

- 수집 관리 Web
- 로그 검색
- 상태 모니터링
- 알림
- 분석 애플리케이션
- 조직별 로컬 애플리케이션
- AI Agent
- 자동화 Workflow

---

## 7. 관리 Web 주요 기능

### 7.1 Fleet Dashboard

- 전체 서버 수
- 연결 정상 서버 수
- 수집 정상 서버 수
- 지연 서버 수
- 실패 서버 수
- 미지원 버전 서버 수
- 최근 수집 파일 수
- 최근 수집 용량
- Parser 실패 수

### 7.2 Server Registry

- 서버 등록
- 서버군 및 모델 관리
- 소프트웨어 버전 관리
- IP 및 접속 정보 관리
- Collection Profile 연결
- 담당 조직 관리
- 활성화 및 비활성화

### 7.3 Connection Test

- 네트워크 연결 확인
- FTP 로그인 확인
- 디렉터리 조회
- 권한 확인
- 서버 시간 확인
- 경로 검증
- 파일 패턴 검증

### 7.4 Collection Profile

- 서버군 및 버전별 프로파일 생성
- 로그별 경로 등록
- 파일명 패턴 등록
- 수집 주기 설정
- Parser 연결
- Revision 관리
- 적용 서버 조회
- 변경 전후 비교

### 7.5 Server Override

- 특정 서버의 경로 변경
- 파일명 패턴 변경
- 수집 주기 변경
- Parser 변경
- 적용 사유 관리
- 프로파일과 Override 충돌 확인

### 7.6 Collection Monitor

- 마지막 연결 시각
- 마지막 파일 발견 시각
- 마지막 다운로드 시각
- 마지막 저장 시각
- 마지막 파싱 시각
- 다음 실행 예정 시각
- 수집 지연
- Queue 상태

### 7.7 Error Center

- 연결 실패
- 인증 실패
- 권한 부족
- 경로 없음
- 파일 생성 중
- 다운로드 실패
- Checksum 오류
- 저장 실패
- 파싱 실패
- 미지원 버전

### 7.8 Raw Artifact Explorer

- 원본 파일 검색
- 원격 경로 조회
- 수집 시각 조회
- Checksum 확인
- 저장 위치 확인
- Parser 실행 이력 확인
- 권한 기반 원본 다운로드

---

## 8. 최소 데이터 모델

초기에는 다음 5개 핵심 Entity를 우선 구현한다.

```text
Server
  ↓
Collection Profile
  ↓
Raw Artifact
  ↓
Parser Run
  ↓
Canonical Event
```

### 8.1 Server

```yaml
server_id: SERVER-001
server_family: SERVER-A
model: MODEL-4000
software_version: 4.0.3
site_id: SITE-1
collection_profile_id: SERVER-A-V4
collection_profile_revision: 18
enabled: true
```

### 8.2 Collection Profile

```yaml
profile_id: SERVER-A-V4
revision: 18
server_family: SERVER-A
version_pattern: 4.*

logs:
  - logical_log_type: ALARM
    remote_path: /history/alarm
    filename_pattern: alarm_*.zip
    polling_interval_seconds: 60
    parser_id: alarm-parser-v4
    retention:                    # 로그 종류별 차등, 삭제 허용
      raw_hot_days: 30            # 즉시 조회용 핫 스토리지 보존
      raw_cold_days: 365         # 이후 저비용 콜드 티어로 이동
      raw_delete_after_days: 1095 # 이후 원본 삭제 (null = 영구보존)
```

> 위 `retention` 값은 예시이며, 로그 종류별 실제 기간은 용량·규정·조회 빈도를 반영해 추후 확정한다.

### 8.3 Raw Artifact

```yaml
artifact_id: ART-001
server_id: SERVER-001
logical_log_type: ALARM

remote_path: /history/alarm
remote_filename: alarm_20260709_1430.zip

source_modified_at: 2026-07-09T14:30:12+09:00
discovered_at: 2026-07-09T14:31:01+09:00
downloaded_at: 2026-07-09T14:31:10+09:00
stored_at: 2026-07-09T14:31:11+09:00

file_size: 2459201
checksum: abcdef123456
storage_path: server-raw/SERVER-001/2026/07/09/...
status: STORED

storage_tier: HOT              # HOT | COLD | ARCHIVED
expires_at: 2029-07-09T14:31:11+09:00   # null = 영구보존
```

### 8.4 Parser Run

```yaml
parser_run_id: PR-001
artifact_id: ART-001

parser_id: alarm-parser
parser_version: 4.2.1

input_schema_version: vendor-alarm-v4
output_schema_version: canonical-alarm-v1

status: SUCCESS
total_records: 15302
success_records: 15294
error_records: 8
```

### 8.5 Canonical Event

```yaml
event_id: EVT-001
event_type: server.alarm.raised
logical_log_type: ALARM
schema_version: canonical-alarm-v1

server_id: SERVER-001

event_time: 2026-07-09T14:30:02+09:00
observed_time: 2026-07-09T14:31:01+09:00
ingested_time: 2026-07-09T14:31:16+09:00

artifact_id: ART-001
parser_run_id: PR-001
source_record_number: 153

code: E2034
severity: ERROR
message: Pressure below limit

payload:
  actual_value: 42.0
  threshold_value: 60.0
  unit: Pa

quality_status: VALID
```

---

## 9. 플랫폼 가치

### 9.1 원천 파이프라인 통제

서버 연결, 버전 판별, 파일 위치, 파일 수집, 원본 저장 및 파싱을 플랫폼이 통제한다.

기존에는 이 정보가 제조사 문서, 로컬 애플리케이션, 운영자 경험에 분산되어 있었다.

플랫폼 도입 후에는 다음 정보가 중앙 자산으로 전환된다.

```text
서버 연결 지식
버전별 경로 지식
로그 지원 범위
파일명 규칙
파서
수집 이력
오류 대응 이력
```

### 9.2 재사용성

새로운 애플리케이션은 서버 접속과 파일 파싱을 다시 구현하지 않는다.

```text
Factory Capability OS
  ↓
Alarm API
Process API
Trace API
Raw Artifact API
  ↓
Application A
Application B
Application C
AI Agent
```

재사용 대상은 데이터뿐 아니라 다음 전체 파이프라인이다.

- Connection
- Version Resolver
- Collection Profile
- Completion Rule
- Parser
- Canonical Schema
- Lineage
- Error Policy

### 9.3 플랫폼 중심의 업무 의존도 형성

플랫폼 사용이 서버에 직접 접근하는 것보다 빠르고 안전하도록 만들어야 한다.

```text
신규 서버 추가
→ Profile 재사용

신규 애플리케이션 개발
→ API 재사용

버전 변경
→ Resolver 및 Profile 수정

신규 로그 지원
→ Logical Log 추가

장애 발생
→ Error Center 및 Lineage 활용
```

시간이 지날수록 조직과 애플리케이션은 플랫폼의 데이터와 Capability를 중심으로 동작하게 된다.

이는 사용자를 강제로 가두는 방식이 아니라, 재사용성과 운영 효율을 통해 자연스럽게 전환비용을 높이는 구조다.

### 9.4 AX 전환 Seed

원본 파일만 저장해서는 AX 기반이 되지 않는다.

다음 정보가 함께 축적되어야 한다.

```text
Server Context
+ Software Version
+ Logical Log Type
+ Source Artifact
+ Parser Version
+ Event Time
+ Data Quality
+ Operational Feedback
```

향후 다음 기능으로 확장할 수 있다.

- 로그 자동 요약
- 서버별 정상 패턴 학습
- 수집 경로 자동 추천
- 신규 버전 차이 분석
- Parser 실패 원인 분류
- 장애 원인 후보 추천
- 유사 장애 검색
- 변경 영향 분석
- 운영 자동화

---

## 10. 1차 MVP 범위

### 10.1 필수 기능

1. Server Registry
2. Collection Profile
3. FTP 연결 테스트
4. 로그 경로 검증
5. 서버별 Version 정보 관리
6. Logical Log 등록
7. Collection Scheduler
8. 신규 파일 탐색
9. 파일 완료 판정
10. 원본 다운로드 및 저장
11. Checksum 및 중복 방지
12. Parser Run 기록
13. 수집 상태 모니터링
14. 오류 관리 및 재시도
15. Server Override
16. 설정 변경 이력
17. 기본 알림

### 10.2 MVP 제외 범위

- 고급 AI 분석
- Root Cause 자동 판정
- 자동 복구
- 서버 제어
- 실시간 Streaming 수집
- Feature Store
- Model Registry
- Knowledge Graph
- 복잡한 Workflow 자동화
- 사용자 정의 대시보드 빌더

---

## 11. 단계별 로드맵

### Phase 1. 원천 수집 통제

```text
Server Registry
Connection
Version
Collection Profile
Raw Artifact
Parser Run
Monitoring
```

목표:

- 서버별 로그 위치 파악
- 수집 성공 여부 가시화
- 원본 보존
- 장애 추적 가능

### Phase 2. 공통 데이터 플랫폼

```text
Logical Log
Canonical Event
Search API
Application SDK
```

목표:

- 애플리케이션의 서버 직접 접근 제거
- 데이터 및 파서 재사용
- 공통 검색 및 분석 기반 제공

### Phase 3. 운영 지식 플랫폼

```text
Incident
Action
Outcome
Playbook
Feedback
```

목표:

- 장애와 조치 이력 연결
- 운영 지식 구조화
- 유사 사례 검색

### Phase 4. AX 플랫폼

```text
AI Search
AI Analysis
AI Recommendation
AI Tool Execution
Controlled Automation
```

목표:

- 서버 운영 데이터 기반 AI 분석
- 운영자의 판단 지원
- 승인 기반 자동화

---

## 12. 성공 지표

### 운영 지표

- 서버 연결 성공률
- 로그 수집 성공률
- 수집 지연 시간
- 누락 파일 수
- 중복 파일 수
- Parser 성공률
- 장애 평균 인지 시간
- 장애 평균 복구 시간

### 플랫폼 지표

- 등록 서버 수
- 재사용 Collection Profile 수
- Logical Log 수
- 플랫폼 API 사용 애플리케이션 수
- 서버 직접 접속 애플리케이션 감소율
- Server Override 비율
- 폐기된 중복 애플리케이션 수

### AX 준비도 지표

- 원본과 Canonical Event 연결률
- 서버 버전 정보 완성도
- 시간 정보 신뢰도
- 데이터 품질 검증률
- 애플리케이션 재사용률
- 운영 피드백 연결률

---

## 13. 주요 위험과 대응

### 13.1 서버별 예외 증가

위험:

- 모든 서버가 Override를 사용하면 프로파일 구조가 무의미해진다.

대응:

- Override 사용 사유 필수
- Override 비율 모니터링
- 동일 Override 반복 시 신규 Profile 승격
- Profile과 Override 충돌 검사

### 13.2 버전 판별 오류

위험:

- 잘못된 Profile이 적용될 수 있다.

대응:

- 판별 근거 저장
- Confidence 관리
- 실패 시 수동 검토
- Profile 적용 전 경로 Dry Run
- 임의 추정 금지

### 13.3 파일 생성 중 다운로드

위험:

- 불완전한 파일을 수집할 수 있다.

대응:

- 크기 안정화
- 완료 Marker
- 임시 확장자 확인
- 수정 시각 기준
- Footer 검사

### 13.4 플랫폼 자체의 거대화

위험:

- Factory Capability OS가 또 다른 단일 레거시가 될 수 있다.

대응:

- Capability 단위 분리
- Control Plane과 Data Plane 분리
- Parser 독립 배포
- 표준 API 제공
- 애플리케이션과 플랫폼 생명주기 분리

---

## 14. 최종 제안

Factory Capability OS는 단순한 로그 수집 시스템이 아니다.

```text
원천 파이프라인 통제
        ↓
서버별·버전별 수집 지식 자산화
        ↓
논리 로그와 표준 데이터 재사용
        ↓
애플리케이션의 플랫폼 중심 전환
        ↓
운영 데이터와 문맥 축적
        ↓
AX 전환 기반 확보
```

핵심 가치는 다음 세 가지다.

1. 서버 제조사 및 버전 차이를 플랫폼 내부로 격리한다.
2. 서버 연결과 로그 처리 기능을 애플리케이션이 재사용하도록 한다.
3. 원본, 문맥, 품질, 처리 이력을 축적해 AX 전환의 기반으로 활용한다.

최종적으로 Factory Capability OS는 다음 방향으로 발전해야 한다.

> 서버에서 생성되는 데이터를 안정적으로 수집하는 것을 넘어, 서버 운영 지식과 Capability를 조직 공통 자산으로 전환하고 애플리케이션과 AI가 이를 반복적으로 재사용할 수 있는 기반을 구축한다.
