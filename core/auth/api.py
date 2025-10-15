from core.user.models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken, AccessToken
from config.utils.exceptions import BadRequest400APIException
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from core.auth.exceptions import ErrorUserNotFound, ErrorWrongCredentials


class CustomTokenObtainPairView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        refresh = None
        access = None

        user_identifier = request.data.get("username")
        password = request.data.get("password")

        if not user_identifier or not password:
            raise BadRequest400APIException("Debes proporcionar un identificador y una contraseña.")

        try:
            if user_identifier.isdigit():
                user = User.objects.filter(id=user_identifier).first() or \
                    User.objects.filter(registration_number=user_identifier).first()
            else:
                user = User.objects.filter(id=user_identifier).first()



            if not user:
                raise ErrorUserNotFound(name=user_identifier)

            if not user.check_password(password):
                raise ErrorWrongCredentials()

            refresh = RefreshToken.for_user(user)
            access = AccessToken.for_user(user)

        except User.DoesNotExist:
            raise ErrorUserNotFound(name=user_identifier)

        return Response(
            {
                "refresh": str(refresh),
                "access": str(access),
            },
            status=200,
        )


class CustomTokenRefreshView(TokenRefreshView):
    pass


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get("refreshToken")
            if not refresh_token:
                raise BadRequest400APIException("El token de actualización es requerido.")

            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=200)

        except Exception as e:
            raise BadRequest400APIException(str(e))
