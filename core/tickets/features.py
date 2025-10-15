from core.tickets.models import Ticket
from config.utils.exceptions import BadRequest400APIException, NotFound404APIException
from datetime import date as day

def list_tickets(date=None):
    if date == "today":
        date = day.today()
        return Ticket.objects.filter(created_at=date)
    return Ticket.objects.all()

def validate_and_update_ticket(ticket_string):
    try:
        ticket = Ticket.objects.get(ticket=ticket_string)

        if ticket.used:
            raise BadRequest400APIException(f"El ticket {ticket} ha sido usado")
        elif ticket.is_valid():
            ticket.used = True
            ticket.save()
            return True
        else:
            raise BadRequest400APIException(f"El ticket {ticket} ha expirado")
    except Ticket.DoesNotExist:
        raise NotFound404APIException(f"El ticket {ticket_string} no existe")


def create_ticket(user, menu):
    ticket = Ticket.objects.create(user=user, menu=menu)

    return ticket