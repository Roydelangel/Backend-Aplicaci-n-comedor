from django.urls import path
from core.auth.api import CustomTokenObtainPairView, CustomTokenRefreshView, LogoutView
from core.menu.api import GetUpdateAndDeleteMenuView, ListAndCreateMenuView
from core.tickets.api import GetUpdateTicketView, ListAndCreateTicketView, TicketStatsView
from core.user.api import (
    update_profile,
    get_user_data,
    CreateAccountView,
)

urlpatterns = [
    path("login", CustomTokenObtainPairView.as_view()),
    path("login/refresh", CustomTokenRefreshView.as_view()),
    path("logout", LogoutView.as_view()),
    #
    path("create", CreateAccountView.as_view()),
    path("user", get_user_data),
    path("profile", update_profile),
    #
    path("menu", ListAndCreateMenuView.as_view()),
    path("menu/<int:menu_id>", GetUpdateAndDeleteMenuView.as_view()),
    #
    path("tickets", ListAndCreateTicketView.as_view()),
    path("tickets/stats", TicketStatsView.as_view()),
    path("tickets/<str:ticket>", GetUpdateTicketView.as_view()),
]
