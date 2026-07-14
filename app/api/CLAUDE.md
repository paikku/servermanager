# Application & Consumer Layer (API) — 로컬 룰

## 책임 (제안서 6.7, 7장)
FastAPI 라우터 계층. 관리 Web·검색·모니터링·알림·AI Agent가 사용할 HTTP API를
제공한다. 이 저장소에서 FastAPI에 의존하는 유일한 레이어다 (조립 지점 제외).

## 참조 자료 — 아래 두 가지만 사용한다
1. **전체 규율**: `/CLAUDE.md` + 제안서 `docs/factory-capability-os.md` §6.7, §7장
2. **다른 레이어의 인터페이스**: `app/interfaces/*.py`

다른 레이어 폴더의 소스코드는 열람·import 모두 금지.

## 이 레이어 고유 룰
- `APIRouter`만 정의한다. `FastAPI()` 앱 생성은 `app/main.py`에서만 한다.
- 하위 기능 접근은 전부 `app/interfaces/`의 Protocol을 통한 의존성 주입으로 받는다.
  라우터가 구현 클래스를 직접 생성하지 않는다.
- 비즈니스 로직을 라우터에 두지 않는다 — 라우터는 요청 검증·계약 호출·응답 변환만.
- 응답에 물리 경로·자격증명·전송 방식 내부 옵션을 노출하지 않는다.
  (예외: Raw Artifact Explorer의 원격 경로 조회 등 제안서 7장에 명시된 관리 기능)
- API 스키마(Pydantic 모델)는 이 폴더 소유다. `app/interfaces/`의 DTO를 그대로
  직렬화해 반환하지 말고 API 전용 응답 모델로 변환한다 (계약과 API의 독립 진화).
