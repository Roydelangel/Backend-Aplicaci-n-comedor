from rest_framework import status
from core.user.permissions import IsSelf
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from core.user.features import update_user, get_user, create_user
from core.user.exceptions import validate_user_and_handle_errors
from rest_framework.decorators import api_view, permission_classes
from core.user.serializer import UpdateUserSerializer, CreateUserSerializer, UserDataSerializer
from rest_framework.views import APIView


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def get_user_data(request):
    user = get_user(request.user.id)
    serialized_user = UserDataSerializer(user)
    return Response(serialized_user.data, status=status.HTTP_200_OK)


class CreateAccountView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = CreateUserSerializer(
            data={
                "id": request.data.get("id"),
                "role": request.data.get("role"),
                "password": request.data.get("password"),
            }
        )
        validate_user_and_handle_errors(serializer)

        create_user(
            user_id=serializer.validated_data.get("id"),
            role=serializer.validated_data.get("role"),
            password=serializer.validated_data.get("password"),
        )

        return Response(status=status.HTTP_201_CREATED)


@api_view(["PUT"])
@permission_classes([IsAuthenticated, IsSelf])
def update_profile(request):
    user = request.user
    serializer = UpdateUserSerializer(
        data={
            "id": user.id,
            "password": request.data.get("password"),
        }
    )
    validate_user_and_handle_errors(serializer)

    updated_user = update_user(
        user_id=user.id,
        role=serializer.validated_data.get("role"),
        password=serializer.validated_data.get("password"),
    )

    serialized_user = UserDataSerializer(updated_user)

    return Response(serialized_user.data, status=status.HTTP_200_OK)