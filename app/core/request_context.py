import time
import uuid
import logging
from typing import Callable

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

log = logging.getLogger("app.request")

class RequestContextMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        start = time.perf_counter()

        request_id = request.headers.get("x-request-id") or str(uuid.uuid4())
        session_id = request.headers.get("x-session-id")

        request.state.request_id = request_id
        request.state.session_id = session_id

        try:
            response: Response = await call_next(request)
        except Exception:
            log.exception(
                "request_failed",
                extra={
                    "request_id": request_id,
                    "session_id": session_id,
                    "method": request.method,
                    "path": request.url.path,
                },
            )
            raise

        latency_ms = round((time.perf_counter() - start) * 1000, 2)

        response.headers["x-request-id"] = request_id
        if session_id:
            response.headers["x-session-id"] = session_id

        log.info(
            "request_done",
            extra={
                "request_id": request_id,
                "session_id": session_id,
                "method": request.method,
                "path": request.url.path,
                "status_code": response.status_code,
                "latency_ms": latency_ms,
            },
        )
        return response
