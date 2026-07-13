"""Collection Runtime Layer 계약 (v0 초안) — 제안서 6.5.

Effective Configuration을 기준으로 실제 수집을 수행한다.
스케줄 → 탐색 → 완료 판정 → 다운로드 → 무결성 → 원본 저장 흐름을 책임진다.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Protocol

from app.interfaces.common import ArtifactId, ErrorCategory, LogicalLogType, ServerId


class CollectionStatus(str, Enum):
    SUCCESS = "SUCCESS"
    PARTIAL = "PARTIAL"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"


@dataclass(frozen=True)
class CollectionResult:
    server_id: ServerId
    logical_log_type: LogicalLogType
    status: CollectionStatus
    started_at: datetime
    finished_at: datetime
    stored_artifact_ids: list[ArtifactId] = field(default_factory=list)
    error_category: ErrorCategory | None = None
    error_detail: str | None = None


class CollectionRuntime(Protocol):
    def collect(
        self, server_id: ServerId, logical_log_type: LogicalLogType
    ) -> CollectionResult:
        """1회 수집 실행. 중복 수집 방지·완료 판정·무결성 검증을 포함한다."""
        ...

    def retry(self, server_id: ServerId, logical_log_type: LogicalLogType) -> CollectionResult:
        """실패 건 수동 재처리."""
        ...
