"""Configuration Resolution Layer 계약 (v0 초안) — 제안서 6.3.

Version Profile + Site Configuration + Server Override = Effective Configuration.
서버별 설정을 직접 복제하지 않고, 프로파일 계층으로 해석한 최종 설정만 노출한다.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from app.interfaces.common import LogicalLogType, ProfileId, ServerId


@dataclass(frozen=True)
class RetentionPolicy:
    """로그 종류별 차등 보존 (제안서 4.3, 8.2). None = 영구보존."""

    raw_hot_days: int | None = None
    raw_cold_days: int | None = None
    raw_delete_after_days: int | None = None


@dataclass(frozen=True)
class LogCollectionSpec:
    """논리 로그 하나에 대한 최종 수집 사양."""

    logical_log_type: LogicalLogType
    remote_path: str
    filename_pattern: str
    polling_interval_seconds: int
    parser_id: str
    retention: RetentionPolicy = field(default_factory=RetentionPolicy)


@dataclass(frozen=True)
class EffectiveConfiguration:
    """수집 런타임이 그대로 실행할 수 있는 서버 1대의 최종 설정."""

    server_id: ServerId
    profile_id: ProfileId
    profile_revision: int
    logs: list[LogCollectionSpec] = field(default_factory=list)


class ConfigurationResolver(Protocol):
    def resolve_effective(self, server_id: ServerId) -> EffectiveConfiguration:
        """프로파일 계층(Profile → Override)을 해석해 최종 설정을 반환한다."""
        ...
