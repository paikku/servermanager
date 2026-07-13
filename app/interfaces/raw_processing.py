"""Raw Storage & Processing Layer 계약 (v0 초안) — 제안서 6.6.

원본(Raw Artifact)은 불변으로 보존하고, Parser Run을 통해 표준 데이터로
변환한다. 파서가 변경되어도 동일 원본을 재처리할 수 있어야 한다(Lineage).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Iterable, Protocol

from app.interfaces.common import ArtifactId, LogicalLogType, ParserRunId, ServerId


class StorageTier(str, Enum):
    HOT = "HOT"
    COLD = "COLD"
    ARCHIVED = "ARCHIVED"


@dataclass(frozen=True)
class RawArtifact:
    artifact_id: ArtifactId
    server_id: ServerId
    logical_log_type: LogicalLogType
    remote_path: str
    remote_filename: str
    file_size: int
    checksum: str
    storage_path: str
    storage_tier: StorageTier
    source_modified_at: datetime | None
    discovered_at: datetime
    downloaded_at: datetime
    stored_at: datetime
    expires_at: datetime | None  # None = 영구보존


@dataclass(frozen=True)
class ParserRun:
    parser_run_id: ParserRunId
    artifact_id: ArtifactId
    parser_id: str
    parser_version: str
    input_schema_version: str
    output_schema_version: str
    status: str  # SUCCESS | PARTIAL | FAILED
    total_records: int
    success_records: int
    error_records: int


class RawArtifactStore(Protocol):
    def store(self, artifact: RawArtifact, content: Iterable[bytes]) -> ArtifactId:
        """원본 저장. 동일 checksum 재저장은 중복으로 처리한다."""
        ...

    def get(self, artifact_id: ArtifactId) -> RawArtifact: ...

    def read(self, artifact_id: ArtifactId) -> Iterable[bytes]:
        """권한 검증을 전제로 한 원본 읽기 (감사 대상)."""
        ...


class ParserExecutor(Protocol):
    def run(self, artifact_id: ArtifactId, parser_id: str) -> ParserRun:
        """지정 파서로 원본을 처리하고 실행 이력(ParserRun)을 기록한다."""
        ...
