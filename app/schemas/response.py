from typing import Generic, TypeVar, Optional, Any
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from fastapi import status

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    status: str
    message: str
    data: Optional[T] = None

    @staticmethod
    def ok(data: T, message: str = "Success") -> JSONResponse:
        content = ApiResponse(status="success", message=message, data=data)
        return JSONResponse(
            status_code=status.HTTP_200_OK, content=jsonable_encoder(content)
        )

    @staticmethod
    def created(data: T, message: str = "Created") -> JSONResponse:
        content = ApiResponse(status="success", message=message, data=data)
        return JSONResponse(
            status_code=status.HTTP_201_CREATED, content=jsonable_encoder(content)
        )

    @staticmethod
    def bad_request(message: str, data: Any = None) -> JSONResponse:
        content = ApiResponse(status="error", message=message, data=data)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST, content=jsonable_encoder(content)
        )

    @staticmethod
    def not_found(message: str = "Resource not found") -> JSONResponse:
        content = ApiResponse(status="error", message=message, data=None)
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND, content=jsonable_encoder(content)
        )

    @staticmethod
    def unauthorized(message: str = "Unauthorized") -> JSONResponse:
        content = ApiResponse(status="error", message=message, data=None)
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED, content=jsonable_encoder(content)
        )

    @staticmethod
    def error(message: str, status_code: int = 500, data: Any = None) -> JSONResponse:
        content = ApiResponse(status="error", message=message, data=data)
        return JSONResponse(status_code=status_code, content=jsonable_encoder(content))
