from datetime import date as day
from django.db.models import Sum
from rest_framework import status
from core.tickets.models import Ticket
from rest_framework.views import APIView
from rest_framework.response import Response
from core.user.permissions import IsAdminUser
from rest_framework.permissions import AllowAny
from config.utils.api import APIViewWithPagination
from core.tickets.exceptions import validate_ticket_and_handle_errors
from core.tickets.serializer import CreateTicketSerializer, TicketSerializer
from core.tickets.features import create_ticket, list_tickets, validate_and_update_ticket

class ListAndCreateTicketView(APIViewWithPagination):
    permission_classes = [AllowAny]

    def get_permissions(self):
        if self.request.method in ["GET"]:
            return [IsAdminUser()]

        return super().get_permissions()

    def get(self, request):
        date = request.query_params.get("date", None)
        tickets = list_tickets(date)
        paginator = self.pagination_class()
        paginated_tickets = paginator.paginate_queryset(tickets, request)
        serialized_list = TicketSerializer(paginated_tickets, many=True)

        return paginator.get_paginated_response(serialized_list.data)

    def post(self, request):
        serializer = CreateTicketSerializer(data=request.data)
        validate_ticket_and_handle_errors(serializer)

        cretaed_ticket = create_ticket(
            user=serializer.validated_data.get("user"),
            menu=serializer.validated_data.get("menu"),
        )
        serialized_ticket = TicketSerializer(cretaed_ticket)
        return Response(serialized_ticket.data, status=status.HTTP_201_CREATED)


class GetUpdateTicketView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request, ticket):
        ticket = validate_and_update_ticket(ticket_string=ticket)
        return Response(status=status.HTTP_202_ACCEPTED)


class TicketStatsView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        date_param = request.query_params.get("date", "today")
        if date_param == "today":
            target_date = day.today()
        else:
            try:
                from datetime import datetime
                target_date = datetime.strptime(date_param, "%Y-%m-%d").date()
            except ValueError:
                target_date = day.today()

        tickets_qs = Ticket.objects.filter(created_at=target_date)
        total = tickets_qs.count()
        used = tickets_qs.filter(used=True).count()
        unused = total - used

        ingresos = tickets_qs.aggregate(
            total=Sum("menu__total_price")
        )["total"] or 0

        desayuno = tickets_qs.filter(menu__schedule="Desayuno").count()
        almuerzo = tickets_qs.filter(menu__schedule="Almuerzo").count()
        comida = tickets_qs.filter(menu__schedule="Comida").count()

        return Response({
            "total": total,
            "used": used,
            "unused": unused,
            "ingresos": float(ingresos),
            "by_schedule": {
                "Desayuno": desayuno,
                "Almuerzo": almuerzo,
                "Comida": comida,
            },
            "date": str(target_date),
        }, status=status.HTTP_200_OK)
