from core.models import MenuItem, Menu
from rest_framework import serializers


class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = ["name", "price"]


class MenuSerializer(serializers.ModelSerializer):
    menu_items = MenuItemSerializer(many=True, read_only=True)
    created_by = serializers.StringRelatedField()

    class Meta:
        model = Menu
        fields = ["id", "schedule", "total_price", "menu_items", "created_at", "created_by"]


class CreateMenuSerializer(serializers.Serializer):
    schedule = serializers.ChoiceField(choices=Menu.MENU_TYPES)
    menu_items = MenuItemSerializer(many=True)

    def validate_menu_items(self, value):
        if not value:
            raise serializers.ValidationError("El menú debe contener al menos un ítem.")
        return value


class UpdateMenuSerializer(serializers.Serializer):
    schedule = serializers.ChoiceField(choices=Menu.MENU_TYPES, required=False)
    menu_items = MenuItemSerializer(many=True, required=False)

    def validate_menu_items(self, value):
        if value is not None and not value:
            raise serializers.ValidationError("El menú debe contener al menos un ítem.")
        return value
