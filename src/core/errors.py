class AppException(Exception):
    def __init__(self, message="Application error"):
        self.message = message


class NotFoundException(AppException):
    def __init__(self, message="Resource not found"):
        super().__init__(message)


class ConflictException(AppException):
    def __init__(self, message="Conflict occurred"):
        super().__init__(message)


class ValidationException(AppException):
    def __init__(self, message="Validation error"):
        super().__init__(message)