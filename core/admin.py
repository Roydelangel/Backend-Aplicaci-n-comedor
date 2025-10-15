from core.models import User, Menu, MenuItem
from django.contrib import admin
from django.contrib.auth.models import Group

from core.tickets.models import Ticket


admin.site.site_title = "Comedor Admin Site"
admin.site.site_header = "Administration Panel"
admin.site.index_title = "Dashboard"
admin.site.unregister(Group)


class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 0


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ["id", "registration_number", "is_superuser", "date_joined"]
    search_fields = ["id", "registration_number"]
    date_hierarchy = "date_joined"


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    inlines = [MenuItemInline]
    date_hierarchy = "created_at"


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    date_hierarchy = "created_at"
