from core.user.models import User
from rest_framework import permissions


class IsSelf(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        user_id = request.data.get("id")
        return user_id and str(user_id) == str(request.user.id)


class IsAdminUser(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return getattr(request.user, "role", None) == User.ADMIN


class IsSelfOrAdminUser(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        user_id = request.data.get("id")
        isSelf = user_id and str(user_id) == str(request.user.id)
        isAdmin = getattr(request.user, "role", None) == User.ADMIN
        return isSelf or isAdmin
