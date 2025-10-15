from core.tickets.serializer import TicketSerializer
from core.user.models import User
from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from django.utils.timezone import now

class UserDataSerializer(serializers.ModelSerializer):
    user_tickets = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ["id", "role", "date_joined", "user_tickets"]
    
    def get_user_tickets(self, obj):
        
        today_tickets = obj.user_tickets.filter(created_at=now().date())
        return TicketSerializer(today_tickets, many=True, context=self.context).data


class CreateUserSerializer(serializers.Serializer):
    id = serializers.CharField(max_length=11, required=True, allow_blank=False)
    password = serializers.CharField(
        required=True, min_length=3, max_length=1000, allow_blank=False
    )
    role = serializers.ChoiceField(choices=User.ROLE_CHOICES, default=User.CLIENT)

    def validate_password(self, value):
        return make_password(value)


class UpdateUserSerializer(serializers.Serializer):
    id = serializers.CharField(max_length=11, required=True)
    password = serializers.CharField(
        required=False, min_length=8, max_length=1000, allow_blank=False
    )
    role = serializers.ChoiceField(choices=User.ROLE_CHOICES, required=False)