# Connection Layer — 로컬 룰

## 책임 (제안서 6.1)
전송 방식과 무관한 공통 연결 정보 관리 + 교체 가능한 Transport Adapter 구현.
1차 지원: FTP/FTPS(파일), DB(레코드·커서 기반 증분).

## 참조 자료 — 아래 두 가지만 사용한다
1. **전체 규율**: `/CLAUDE.md` + 제안서 `docs/factory-capability-os.md` §6.1
2. **다른 레이어의 인터페이스**: `app/interfaces/*.py`

다른 레이어 폴더(`app/discovery/` 등)의 소스코드는 열람·import 모두 금지.

## 구현 대상 계약
`app/interfaces/connection.py` — `TransportAdapter` (connect / list / stat / read / close), `ConnectionInfo`.
계약 변경이 필요하면 인터페이스 파일과 함께 같은 커밋에서 변경한다.

## 이 레이어 고유 룰
- **버전별 로그 경로를 알지 못한다.** 경로·패턴은 항상 인자로 받는다.
- 전송 방식 고유 옵션(FTP Passive Mode, DB 커넥션 풀 설정 등)은 이 폴더 내부에만 존재.
  공통 계약(`ConnectionInfo`)에 새 전송 방식 고유 필드를 추가하지 않는다.
- 자격증명은 참조(`credential_ref`)만 다루고 실제 비밀값을 로그·예외 메시지에 남기지 않는다.
- 신규 전송 방식(SFTP, SMB, OPC-UA, REST 등)은 Adapter 구현 추가만으로 확장한다 —
  상위 레이어 변경을 유발하면 설계 위반.
- 연결 실패는 `ErrorCategory`로 분류 가능한 예외로 던진다 (재시도 판단은 상위 소관).
