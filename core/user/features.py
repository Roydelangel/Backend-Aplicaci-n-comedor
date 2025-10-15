from core.user.models import User
from config.utils.exceptions import NotFound404APIException


def get_user(user_id: str):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        raise NotFound404APIException(f"Usuario con id {user_id} no encontrado")

    return user


def create_user(user_id: str, role: str, password: str = "12345678"):
    new_user = User.objects.create(id=user_id, role=role)
    new_user.set_password(password)
    new_user.save()
    return new_user


def update_user(user_id: str, role: str = None, password: str = None):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        raise NotFound404APIException(f"Usuario con id {user_id} no encontrado")

    if role:
        user.role = role

    if password:
        user.set_password(password)

    user.full_clean()
    user.save()
    return user


def delete_user(user_id: str):
    try:
        user = User.objects.get(id=user_id)
        user.delete()
    except User.DoesNotExist:
        raise NotFound404APIException(f"Usuario con id {user_id} no encontrado")
