"""Discovery & Version Resolution Layer 계약 (v0 초안) — 제안서 6.2.

서버 접속 후 제한된 범위에서 버전 판별 근거를 탐색한다.
판별 실패 시 임의의 프로파일을 적용하지 않는다 (임의 추정 금지).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Protocol

from app.interfaces.common import ServerId


class ResolutionStatus(str, Enum):
    RESOLVED = "RESOLVED"
    VERSION_UNKNOWN = "VERSION_UNKNOWN"
    UNSUPPORTED = "UNSUPPORTED"
    MANUAL_REVIEW_REQUIRED = "MANUAL_REVIEW_REQUIRED"


@dataclass(frozen=True)
class VersionResolution:
    """판별 결과. 근거(resolution_source)와 확신도(confidence)를 반드시 보존한다."""

    server_id: ServerId
    status: ResolutionStatus
    server_family: str | None = None
    software_version: str | None = None
    confidence: float | None = None  # 0.0 ~ 1.0
    resolution_source: list[str] = field(default_factory=list)


class VersionResolver(Protocol):
    def resolve(self, server_id: ServerId) -> VersionResolution:
        """버전 판별을 수행하고 근거와 함께 결과를 반환한다."""
        ...
