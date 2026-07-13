"""Factory Capability OS — 조립 지점 (Composition Root).

이 파일만 모든 레이어 패키지를 import할 수 있다 (전체 규율 §2).
여기서 인터페이스 ↔ 구현을 연결(DI)하고 app/api/ 의 라우터를 등록한다.
실행: uvicorn app.main:app
"""

from fastapi import FastAPI

app = FastAPI(title="Factory Capability OS")

# 레이어 구현이 추가되면 여기서 조립한다. 예:
#   from app.connection.ftp_adapter import FtpAdapter        # 구현 import는 여기서만
#   from app.api.servers import router as servers_router
#   app.include_router(servers_router)
