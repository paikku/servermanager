"""Connection Layer 계약 (v0 초안) — 제안서 6.1.

전송 방식과 무관한 공통 연결 정보만 노출하고, 실제 전송은 Transport Adapter에
위임한다. 전송 방식 고유 옵션(FTP Passive Mode 등)은 구현 내부에만 존재하며
이 계약에 노출하지 않는다. 이 레이어는 버전별 로그 경로를 알지 못한다.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Iterable, Protocol

from app.interfaces.common import ServerId, TransportType


@dataclass(frozen=True)
class ConnectionInfo:
    """전송 방식 불문 공통 연결 정보."""

    server_id: ServerId
    host: str
    port: int
    transport_type: TransportType
    credential_ref: str  # 자격증명은 참조만. 실제 값은 보안 계층(추후 상세화) 소관.
    timeout_seconds: float = 30.0
    max_concurrent: int = 1


@dataclass(frozen=True)
class TargetStat:
    """수집 대상 메타 (파일: 수정시각·크기 / DB: 커서·행수)."""

    name: str
    size: int | None
    modified_at: datetime | None
    cursor: str | None = None


class TransportAdapter(Protocol):
    """모든 전송 방식이 구현하는 최소 인터페이스 (connect / list / stat / read)."""

    def connect(self, info: ConnectionInfo) -> None:
        """서버/DB 연결. 실패 시 ErrorCategory로 분류 가능한 예외를 던진다."""
        ...

    def list(self, path: str, pattern: str) -> list[str]:
        """대상 후보 열거 (파일 목록 / 쿼리 결과 집합)."""
        ...

    def stat(self, target: str) -> TargetStat:
        """대상 메타 조회."""
        ...

    def read(self, target: str) -> Iterable[bytes]:
        """실제 수집 (파일 다운로드 / 레코드 배치 조회)."""
        ...

    def close(self) -> None: ...
