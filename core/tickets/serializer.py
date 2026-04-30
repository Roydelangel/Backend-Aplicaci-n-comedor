from rest_framework import serializers

from core.menu.models import Menu
from core.menu.serializer import MenuSerializer
from core.tickets.models import Ticket
from core.user.models import User


class TicketSerializer(serializers.ModelSerializer):
    menu = MenuSerializer()
    user = serializers.StringRelatedField()

    class Meta:
        model = Ticket
        fields = ["id", "ticket", "user", "menu", "used", "created_at"]


class CreateTicketSerializer(serializers.Serializer):
    menu = serializers.IntegerField(required=True, allow_null=False)
    user = serializers.CharField(required=True, allow_null=False, allow_blank=False)

    def validate_menu(self, menu):
        try:
            menu = Menu.objects.get(id=menu)
            return menu
        except Menu.DoesNotExist:
            raise serializers.ValidationError(detail=f"Invalid menu: {menu}")

    def validate_user(self, user):
        try:
            user = User.objects.get(id=user)
            return user
        except User.DoesNotExist:
            raise serializers.ValidationError(detail=f"Invalid user: {user}")

    def validate(self, attrs):
        user = attrs.get("user")
        menu = attrs.get("menu")
        tickets = Ticket.objects.filter(user=user, menu=menu)
        
        if len(tickets) > 0:
            raise serializers.ValidationError(detail="Ya posees este menú")
        
        return attrs
