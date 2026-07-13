from rest_framework.exceptions import APIException


class BaseAPIException(APIException):
    status_code = 400
    default_detail = "An error occurred"
    default_code = "error"


class ResourceNotFoundException(BaseAPIException):
    status_code = 404
    default_detail = "Resource not found"
    default_code = "not_found"


class ValidationException(BaseAPIException):
    status_code = 400
    default_detail = "Validation error"
    default_code = "validation_error"


class UnauthorizedException(BaseAPIException):
    status_code = 401
    default_detail = "Unauthorized"
    default_code = "unauthorized"


class ForbiddenException(BaseAPIException):
    status_code = 403
    default_detail = "Forbidden"
    default_code = "forbidden"
