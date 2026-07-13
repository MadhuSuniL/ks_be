from typing import Any, Dict, Optional
from rest_framework.response import Response
from rest_framework import status
from apps.common.constants import ResponseMessages
from apps.common.exceptions import ResourceNotFoundException


class BaseController:
    """
    Base controller class with common response methods.
    """

    @staticmethod
    def success_response(
        data: Any = None,
        message: str = ResponseMessages.SUCCESS.value,
        status_code: int = status.HTTP_200_OK,
    ) -> Response:
        return Response(
            {
                "success": True,
                "message": message,
                "data": data,
            },
            status=status_code,
        )

    @staticmethod
    def error_response(
        message: str = "An error occurred",
        errors: Optional[Dict] = None,
        status_code: int = status.HTTP_400_BAD_REQUEST,
    ) -> Response:
        return Response(
            {
                "success": False,
                "message": message,
                "errors": errors or {},
            },
            status=status_code,
        )

    @staticmethod
    def get_object_or_404(model_class, pk: str):
        try:
            return model_class.objects.get(pk=pk)
        except model_class.DoesNotExist:
            raise ResourceNotFoundException
