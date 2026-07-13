"""Canonical Data & Capability Layer 계약 (v0 초안) — 제안서 6.4, 4.5.

물리 경로·파일 포맷을 논리 로그로 추상화하고, 표준 이벤트(Canonical Event)와
Capability를 상위 소비자에게 제공한다. 소비자는 버전별 경로를 알 수 없다.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Protocol

from app.interfaces.common import ArtifactId, LogicalLogType, ParserRunId, ServerId


@dataclass(frozen=True)
class CanonicalEvent:
    event_id: str
    event_type: str  # 예: server.alarm.raised
    logical_log_type: LogicalLogType
    schema_version: str  # 예: canonical-alarm-v1
    server_id: ServerId
    event_time: datetime
    observed_time: datetime
    ingested_time: datetime
    artifact_id: ArtifactId  # Lineage: 원본 추적
    parser_run_id: ParserRunId
    code: str | None = None
    severity: str | None = None
    message: str | None = None
    payload: dict[str, Any] = field(default_factory=dict)
    quality_status: str = "VALID"


@dataclass(frozen=True)
class EventQuery:
    logical_log_type: LogicalLogType
    server_ids: list[ServerId] = field(default_factory=list)
    event_time_from: datetime | None = None
    event_time_to: datetime | None = None
    limit: int = 100


class CanonicalEventSearch(Protocol):
    def search(self, query: EventQuery) -> list[CanonicalEvent]:
        """논리 로그 기준 표준 이벤트 검색. 물리 경로는 노출하지 않는다."""
        ...


class CapabilityInvoker(Protocol):
    """UI·API·자동화·AI가 동일하게 사용하는 Capability 실행 계약 (제안서 4.5)."""

    def invoke(self, capability: str, params: dict[str, Any]) -> dict[str, Any]:
        """예: server.connection.test, server.log.collect, server.raw.download"""
        ...
