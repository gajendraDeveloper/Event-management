from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.core.logging import logger

# Custom Application Exception Base
class EventSphereException(Exception):
    def __init__(self, message: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        self.message = message
        self.status_code = status_code
        super().__init__(message)

class NotFoundException(EventSphereException):
    def __init__(self, message: str = "Requested resource not found"):
        super().__init__(message, status_code=status.HTTP_404_NOT_FOUND)

class CredentialsException(EventSphereException):
    def __init__(self, message: str = "Could not validate credentials"):
        super().__init__(message, status_code=status.HTTP_401_UNAUTHORIZED)

class AccessDeniedException(EventSphereException):
    def __init__(self, message: str = "Access Denied: Insufficient permissions"):
        super().__init__(message, status_code=status.HTTP_403_FORBIDDEN)

def setup_exception_handlers(app: FastAPI) -> None:
    # 1. Custom app exceptions handler
    @app.exception_handler(EventSphereException)
    async def custom_exception_handler(request: Request, exc: EventSphereException):
        logger.error(f"EventSphereError [{exc.status_code}] on {request.method} {request.url.path}: {exc.message}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.message}
        )

    # 2. Pydantic request validation exceptions handler
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        logger.warning(f"Validation error on {request.method} {request.url.path}: {exc.errors()}")
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={
                "detail": "Input validation failed. Please check field requirements.",
                "errors": exc.errors()
            }
        )

    # 3. Catch-all unexpected exceptions handler
    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception):
        logger.critical(f"Unhandled Exception on {request.method} {request.url.path}: {str(exc)}", exc_info=True)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "An unexpected error occurred. Please contact system support."}
        )
