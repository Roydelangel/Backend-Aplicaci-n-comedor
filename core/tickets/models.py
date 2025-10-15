import secrets
from datetime import date
from django.db import models
from functools import partial
from core.menu.models import Menu
from core.user.models import User


class Ticket(models.Model):
    ticket = models.CharField(max_length=100, unique=True)
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="user_tickets"
    )
    menu = models.ForeignKey(
        Menu, on_delete=models.CASCADE, related_name="menu_tickets"
    )
    token = models.CharField(max_length=20, default=partial(secrets.token_urlsafe, 12))
    used = models.BooleanField(default=False)
    created_at = models.DateField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.ticket = f"{self.token}{self.menu.id}-{self.user.id}"
        super().save(*args, **kwargs)

    def is_valid(self):
        return self.created_at == date.today()

    class Meta:
        unique_together = ("user", "menu")
