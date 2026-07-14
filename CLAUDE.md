# Factory Capability OS — 전체 규율 (Global Rules)

> 이 문서는 저장소 전체에 적용되는 **유일한 공통 규율**이다.
> 각 레이어 폴더(`app/<layer>/`)의 `CLAUDE.md`는 이 문서를 전제로 한 **로컬 룰**만 담는다.
> 두 문서가 충돌하면 이 문서가 우선한다.

관련 배경: `docs/factory-capability-os.md` (제안서, 특히 5장 전체 아키텍처 · 6장 레이어별 역할)

---

## 1. 폴더 구조 (레이어 = 폴더)

하나의 FastAPI 애플리케이션으로 개발하되, 레이어마다 폴더를 지정하고 서로 격리한다.

```text
app/
  main.py            # 조립 지점 (Composition Root) — 유일하게 모든 레이어를 import 가능
  interfaces/        # 루트 인터페이스 — 레이어 간 유일한 공유 계약
    common.py        #   공유 타입 (ID, 논리 로그, 상태 enum 등)
    connection.py    #   Connection Layer 계약
    discovery.py     #   Discovery & Version Resolution Layer 계약
    configuration.py #   Configuration Resolution Layer 계약
    collection.py    #   Collection Runtime Layer 계약
    raw_processing.py#   Raw Storage & Processing Layer 계약
    canonical.py     #   Canonical Data & Capability Layer 계약
  connection/        # 6.1 Connection Layer (Transport Adapter)
  discovery/         # 6.2 Discovery & Version Resolution Layer
  configuration/     # 6.3 Configuration Resolution Layer
  collection/        # 6.5 Collection Runtime Layer
  raw_processing/    # 6.6 Raw Storage & Processing Layer
  canonical/         # 6.4 Logical Log + Canonical Data & Capability Layer
  api/               # 6.7 Application & Consumer Layer (FastAPI 라우터)
```

## 2. 격리 원칙 (가장 중요한 규칙)

각 레이어 모듈을 개발할 때 **다른 레이어의 소스코드를 열람하거나 import하지 않는다.**
다른 레이어는 오직 루트 인터페이스(`app/interfaces/`)로만 참고한다.

### import 허용/금지

| 대상 | 허용 여부 |
|---|---|
| 표준 라이브러리 / 서드파티 패키지 | 허용 |
| 자기 폴더 내부 모듈 (`app.<자기레이어>.*`) | 허용 |
| `app.interfaces.*` | 허용 (레이어 간 참조의 유일한 통로) |
| 다른 레이어 패키지 (`app.connection` 등) | **금지** |
| `app.main` | **금지** |

예외는 단 하나, `app/main.py`(조립 지점)만 모든 레이어 패키지를 import하여
인터페이스 ↔ 구현을 연결(DI)하고 라우터를 등록한다.

### 작업 시 참조 자료

레이어 폴더 안에서 작업할 때 참고할 자료는 아래 **두 가지로 고정**한다.

1. **전체 규율** — 이 문서 (`/CLAUDE.md`) 와 제안서(`docs/factory-capability-os.md`)의 해당 레이어 절
2. **다른 레이어의 인터페이스** — `app/interfaces/*.py`

다른 레이어 폴더의 구현 파일은 근거 자료로 사용하지 않는다.

## 3. 인터페이스 (루트 계약) 규칙

- 레이어가 외부에 제공하는 기능은 반드시 `app/interfaces/<레이어>.py`의
  `Protocol`/DTO로 먼저 선언하고, 레이어 폴더에서 이를 구현한다.
- 인터페이스에 노출하는 타입은 `app/interfaces/` 안에서 완결되어야 한다
  (구현 레이어의 내부 타입을 계약에 노출하지 않는다).
- 변경은 **additive-first**: 기존 시그니처를 깨는 변경은 영향 레이어를 명시하고
  인터페이스 파일과 해당 구현을 같은 커밋에서 함께 변경한다.
- 전송 방식·벤더·버전 고유의 개념은 인터페이스에 노출하지 않는다
  (예: FTP Passive Mode는 Connection 구현 내부 옵션).

## 4. 하나의 FastAPI 애플리케이션

- FastAPI 앱 인스턴스는 `app/main.py`에서 **한 번만** 생성한다.
- HTTP 라우터(`APIRouter`)는 `app/api/`(Application & Consumer Layer)에만 둔다.
  하위 레이어는 FastAPI에 의존하지 않는다 (프레임워크 독립).
- 실행: `uvicorn app.main:app`

## 5. 공통 코딩 규약

- Python, snake_case, 타입 힌트 필수 (공개 함수/메서드).
- 시간은 항상 timezone-aware(`datetime` + tz)로 다루고, 직렬화는 ISO 8601.
- 원본(Raw Artifact)은 불변 — 수정 금지, 보존기간은 로그 종류별 Retention 정책으로만 관리.
- 버전 판별 실패 시 임의 추정 금지 (`VERSION_UNKNOWN` / `UNSUPPORTED` / `MANUAL_REVIEW_REQUIRED`).
- 오류는 분류 가능한 형태로 (연결 실패 / 인증 실패 / 경로 없음 / 파싱 실패 등 — 제안서 7.7 참조).

## 6. 레이어별 로컬 룰

각 레이어 폴더의 `CLAUDE.md`가 그 폴더 안에서의 추가 규칙을 정의한다.
해당 폴더에서 작업할 때는 **전체 규율 + 그 폴더의 로컬 룰**을 함께 따른다.
