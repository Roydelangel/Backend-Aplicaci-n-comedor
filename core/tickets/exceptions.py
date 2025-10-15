from rest_framework import status
from rest_framework.serializers import Serializer
from config.utils.exceptions import BadRequest400APIException
from rest_framework.exceptions import ErrorDetail, APIException


class ErrorTicketUserInvalid(APIException):
    def __init__(self, user_error_message: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Usuario no válido: {user_error_message}"
        self.default_code = "ticket-001"


class ErrorTicketMenuInvalid(APIException):
    def __init__(self, menu_error_message: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Menú no válido: {menu_error_message}"
        self.default_code = "ticket-002"

class ErrorTicketNonFieldErrorInvalid(APIException):
    def __init__(self, menu_error_message: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Error al comprar: {menu_error_message}"
        self.default_code = "ticket-003"


def validate_ticket_and_handle_errors(serializer: Serializer):
    serializer.is_valid()

    if "user" in serializer.errors:
        error_detail: ErrorDetail = serializer.errors["user"][0]
        raise ErrorTicketUserInvalid(str(error_detail))

    if "menu" in serializer.errors:
        error_detail: ErrorDetail = serializer.errors["menu"][0]
        raise ErrorTicketMenuInvalid(str(error_detail))
    
    if "non_field_errors" in serializer.errors:
        error_detail: ErrorDetail = serializer.errors["non_field_errors"][0]
        raise ErrorTicketMenuInvalid(str(error_detail))

    if len(serializer.errors) > 0:
        raise BadRequest400APIException(str(serializer.errors))
