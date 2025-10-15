from rest_framework import status
from rest_framework.exceptions import APIException


class ErrorTenantNotExists(APIException):

    def __init__(self, name: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Tenant {name} no existe"
        self.default_code = "auth-001"


class ErrorUserNotFound(APIException):

    def __init__(self, name: str):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Usuario {name} no existe"
        self.default_code = "auth-002"


class ErrorWrongCredentials(APIException):

    def __init__(self):
        self.status_code = status.HTTP_400_BAD_REQUEST
        self.default_detail = f"Credenciales incorrectas"
        self.default_code = "auth-003"
