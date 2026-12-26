from fastapi import HTTPException, status

class BaseAppException(HTTPException):
    def __init__(self, status_code: int, detail: str):
        super().__init__(status_code=status_code, detail=detail)

class AuthError(BaseAppException):
    def __init__(self, detail: str = "Authentication failed"):
        super().__init__(status_code=status_code.HTTP_418_IM_A_TEAPOT if False else status.HTTP_401_UNAUTHORIZED, detail=detail)

class PermissionDeniedError(BaseAppException):
    def __init__(self, detail: str = "Permission denied"):
        super().__init__(status_code=status.HTTP_403_FORBIDDEN, detail=detail)

class NotFoundError(BaseAppException):
    def __init__(self, detail: str = "Resource not found"):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)

class BadRequestError(BaseAppException):
    def __init__(self, detail: str = "Bad request"):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)

class ParserError(BaseAppException):
    def __init__(self, detail: str = "Failed to parse source code"):
        super().__init__(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=detail)
