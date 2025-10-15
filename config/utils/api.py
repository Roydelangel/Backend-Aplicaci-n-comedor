from rest_framework.views import APIView
from config.utils.pagination import DefaultPagination


class APIViewWithPagination(APIView):
    pagination_class = DefaultPagination
