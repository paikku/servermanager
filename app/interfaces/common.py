"""레이어 간 공유 계약 타입 (v0 초안).

모든 레이어가 공통으로 사용하는 식별자·enum·기본 DTO만 둔다.
특정 레이어의 내부 개념(예: FTP 옵션, 파서 내부 상태)은 여기에 두지 않는다.
"""

from __future__ import annotations

from enum import Enum

# 식별자는 우선 문자열 alias로 시작한다 (예: "SERVER-001").
ServerId = str
ArtifactId = str
ParserRunId = str
ProfileId = str


class LogicalLogType(str, Enum):
    """물리 경로/포맷과 무관한 업무 논리 로그 (제안서 3장)."""

    ALARM = "ALARM"
    PROCESS = "PROCESS"
    TRACE = "TRACE"
    RECIPE = "RECIPE"
    CONFIGURATION = "CONFIGURATION"
    MAINTENANCE = "MAINTENANCE"


class TransportType(str, Enum):
    """1차 지원 Transport (제안서 6.1). 확장 시 additive로만 추가한다."""

    FTP = "FTP"
    FTPS = "FTPS"
    DB = "DB"


class ErrorCategory(str, Enum):
    """오류 분류 (제안서 7.7 Error Center 기준)."""

    CONNECTION_FAILED = "CONNECTION_FAILED"
    AUTH_FAILED = "AUTH_FAILED"
    PERMISSION_DENIED = "PERMISSION_DENIED"
    PATH_NOT_FOUND = "PATH_NOT_FOUND"
    FILE_IN_PROGRESS = "FILE_IN_PROGRESS"
    DOWNLOAD_FAILED = "DOWNLOAD_FAILED"
    CHECKSUM_MISMATCH = "CHECKSUM_MISMATCH"
    STORE_FAILED = "STORE_FAILED"
    PARSE_FAILED = "PARSE_FAILED"
    UNSUPPORTED_VERSION = "UNSUPPORTED_VERSION"
