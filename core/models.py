from core.user.models import User
from core.menu.models import Menu, MenuItem
from core.tickets.models import Ticket
from auditlog.registry import auditlog


auditlog.register(User)
auditlog.register(Menu)
auditlog.register(Ticket)