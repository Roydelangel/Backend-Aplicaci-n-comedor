from rest_framework import status
from rest_framework.exceptions import ErrorDetail
from rest_framework.serializers import Serializer
from rest_framework.exceptions import APIException
from config.utils.exceptions import BadRequest400APIException


class ErrorUserInvalidID(APIException):
    def __init__(self, id_error_message: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Error en ID: {id_error_message}"
        self.default_code = "user-001"


class ErrorUserInvalidPassword(APIException):
    def __init__(self, password_error_message: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Error en contraseña: {password_error_message}"
        self.default_code = "user-002"


class ErrorUserInvalidRole(APIException):
    def __init__(self, role_error_message: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Error en rol: {role_error_message}"
        self.default_code = "user-003"


def validate_user_and_handle_errors(serializer: Serializer):
    serializer.is_valid()

    if "id" in serializer.errors:
        error_detail: ErrorDetail = serializer.errors["id"][0]
        raise ErrorUserInvalidID(str(error_detail))

    if "password" in serializer.errors:
        error_detail: ErrorDetail = serializer.errors["password"][0]
        raise ErrorUserInvalidPassword(str(error_detail))

    if "role" in serializer.errors:
        error_detail: ErrorDetail = serializer.errors["role"][0]
        raise ErrorUserInvalidRole(str(error_detail))

    if len(serializer.errors) > 0:
        raise BadRequest400APIException(str(serializer.errors))
