from rest_framework import status
from rest_framework.serializers import Serializer
from config.utils.exceptions import BadRequest400APIException
from rest_framework.exceptions import APIException, ErrorDetail


class ErrorMenuInvalidSchedule(APIException):
    def __init__(self, schedule_error_message: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Error en el horario del menú: {schedule_error_message}"
        self.default_code = "menu-001"


class ErrorMenuInvalidItems(APIException):
    def __init__(self, items_error_message: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Error en los ítems del menú: {items_error_message}"
        self.default_code = "menu-002"


class ErrorMenuItemInvalidName(APIException):
    def __init__(self, name_error_message: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Error en el nombre del ítem: {name_error_message}"
        self.default_code = "menuitem-001"


class ErrorMenuItemInvalidPrice(APIException):
    def __init__(self, price_error_message: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Error en el precio del ítem: {price_error_message}"
        self.default_code = "menuitem-002"


def validate_create_menu_and_handle_errors(serializer: Serializer):
    serializer.is_valid()

    if "schedule" in serializer.errors:
        error_detail: ErrorDetail = serializer.errors["schedule"][0]
        raise ErrorMenuInvalidSchedule(str(error_detail))

    if "menu_items" in serializer.errors:
        error_detail: ErrorDetail = serializer.errors["menu_items"][0]
        raise ErrorMenuInvalidItems(str(error_detail))

    if "menu_items" in serializer.validated_data:
        for index, item_errors in enumerate(serializer.errors.get("menu_items", [])):
            if "name" in item_errors:
                raise ErrorMenuItemInvalidName(
                    f"Ítem {index + 1}: {item_errors['name'][0]}"
                )
            if "price" in item_errors:
                raise ErrorMenuItemInvalidPrice(
                    f"Ítem {index + 1}: {item_errors['price'][0]}"
                )

    if len(serializer.errors) > 0:
        raise BadRequest400APIException(str(serializer.errors))
