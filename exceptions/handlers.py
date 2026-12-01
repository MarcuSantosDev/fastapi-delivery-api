from datetime import datetime, timezone

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from exceptions.standard import StandardException


async def standard_exception_handler(
    request: Request,
    exception: StandardException
):
    return JSONResponse(
        status_code=exception.status_code,
        content={
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "status": exception.status_code,
            "error": exception.error,
            "message": exception.message,
            "path": request.url.path
        }
    )


def register_exception_handlers(app: FastAPI):
    app.add_exception_handler(
        StandardException,
        standard_exception_handler
    )