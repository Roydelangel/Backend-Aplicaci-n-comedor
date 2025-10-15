from core.models import User
from django.contrib import admin


class UserInline(admin.TabularInline):
    model = User
    extra = 0
    fieldsets = [
        (
            None,
            {
                "fields": ["email", "password", "role", "is_active"],
            },
        ),
    ]