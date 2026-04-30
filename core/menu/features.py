from core.models import Menu
from django.db import transaction
from django.utils.timezone import now
from config.utils.exceptions import NotFound404APIException, BadRequest400APIException


def get_menu(menu_id: int):
    try:
        menu = Menu.objects.get(id=menu_id)
    except Menu.DoesNotExist:
        raise NotFound404APIException(
            f"No hay un menú con id: {menu_id}"
        )

    return menu


def list_menus(date=None):
    if date is None:
        return Menu.objects.all()
    elif date == "today":
        date = now().date()
    return Menu.objects.filter(created_at=date)


def create_menu(schedule: str, menu_items: list):
    if not menu_items:
        raise BadRequest400APIException("El menú debe contener al menos un ítem.")

    today = now().date()
    if Menu.objects.filter(schedule=schedule, created_at=today).exists():
        raise BadRequest400APIException(f"Ya existe un menú para el horario '{schedule}' en el día de hoy.")

    menu = Menu.objects.create(schedule=schedule)

    for item in menu_items:
        menu.menu_items.create(name=item["name"], price=item["price"])

    menu.update_total_price()
    return menu


def update_menu(menu_id: int, schedule: str = None, menu_items: list = None):
    try:
        menu = Menu.objects.get(id=menu_id)
    except Menu.DoesNotExist:
        raise NotFound404APIException(f"Menú con id {menu_id} no encontrado")

    if schedule and schedule != menu.schedule:
        if Menu.objects.filter(schedule=schedule, created_at=menu.created_at).exclude(id=menu.id).exists():
            raise BadRequest400APIException(f"Ya existe un menú para el horario '{schedule}' en la fecha {menu.created_at}.")
        menu.schedule = schedule

    if menu_items is not None:
        with transaction.atomic():
            menu.menu_items.all().delete()
            for item in menu_items:
                menu.menu_items.create(name=item["name"], price=item["price"])

    menu.full_clean()
    menu.save()
    menu.update_total_price()
    return menu


def delete_menu(menu_id: int):
    try:
        menu = Menu.objects.get(id=menu_id)
        menu.delete()
    except Menu.DoesNotExist:
        raise NotFound404APIException(f"Menú con id {menu_id} no encontrado")
