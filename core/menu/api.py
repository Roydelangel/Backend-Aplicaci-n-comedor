from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from config.utils.api import APIViewWithPagination
from config.utils.exceptions import NotFound404APIException
from core.menu.exceptions import validate_create_menu_and_handle_errors
from core.menu.features import (
    get_menu,
    list_menus,
    create_menu,
    update_menu,
    delete_menu,
)
from core.menu.serializer import (
    CreateMenuSerializer,
    MenuSerializer,
    UpdateMenuSerializer,
)


class ListAndCreateMenuView(APIViewWithPagination):
    permission_classes = [AllowAny]

    def get(self, request):
        date = request.query_params.get("date", None)
        menus = list_menus(date=date)

        paginator = self.pagination_class()
        paginated_menus = paginator.paginate_queryset(menus, request)
        serialized_list = MenuSerializer(paginated_menus, many=True)

        return paginator.get_paginated_response(serialized_list.data)

    def post(self, request):
        serializer = CreateMenuSerializer(data=request.data)
        validate_create_menu_and_handle_errors(serializer)

        created_menu = create_menu(
            schedule=serializer.validated_data.get("schedule"),
            menu_items=serializer.validated_data.get("menu_items"),
        )
        serialized_menu = MenuSerializer(created_menu)
        return Response(serialized_menu.data, status=status.HTTP_201_CREATED)


class GetUpdateAndDeleteMenuView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, menu_id):
        menu = get_menu(menu_id=menu_id)
        if not menu:
            raise NotFound404APIException(
                "No se encontró un menú para este horario y fecha."
            )

        serialized_menu = MenuSerializer(menu)
        return Response(serialized_menu.data, status=status.HTTP_200_OK)

    def post(self, request, menu_id):
        serializer = UpdateMenuSerializer(data=request.data)
        validate_create_menu_and_handle_errors(serializer)

        updated_menu = update_menu(
            menu_id=menu_id,
            schedule=serializer.validated_data.get("schedule"),
            menu_items=serializer.validated_data.get("menu_items"),
        )
        serialized_menu = MenuSerializer(updated_menu)
        return Response(serialized_menu.data, status=status.HTTP_200_OK)

    def delete(self, request, menu_id):
        delete_menu(menu_id)
        return Response(status=status.HTTP_204_NO_CONTENT)
