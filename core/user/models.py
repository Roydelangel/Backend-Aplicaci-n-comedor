from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.contrib.auth.hashers import make_password

from secrets import token_urlsafe
from functools import partial

class UserManager(BaseUserManager):
    def create_user(self, id, password, **extra_fields):
        if not id:
            raise ValueError("The id field must be set")

        user = self.model(id=id, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, id, password, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(id, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    ADMIN = "Admin"
    CLIENT = "Client"

    ROLE_CHOICES = [(ADMIN, "Admin"), (CLIENT, "Client")]

    id = models.CharField(max_length=11, unique=True, auto_created=False)
    registration_number = models.BigAutoField(auto_created=True, unique=True, primary_key=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default=CLIENT)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    date_joined = models.DateTimeField(auto_now=True)
    objects = UserManager()

    USERNAME_FIELD = "id"
    REQUIRED_FIELDS = ["password"]

    def __str__(self) -> str:
        return f"{self.id}"

    def save(self, *args, **kwargs):
        if self.password and not self.password.startswith("pbkdf2_sha256$"):
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
        ordering = ["date_joined"]
        

class PasswordResetTracker(models.Model):
    token = models.CharField(max_length=30, default=partial(token_urlsafe, 16), unique=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, unique=True)