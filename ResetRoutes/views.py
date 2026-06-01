from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .utils import get_JWT


class LoginView(APIView):
    def post(self, request):

        # Check if the User is active or not
        user = authenticate(
            username=request.data.get("username"),
            password=request.data.get("password"),
        )

        if not user:
            raise AuthenticationFailed("Invalid User")

        else:
            return Response(get_JWT(user))


# For logged-in Users
class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user

        old_password = request.data.get("old_password")
        new_password = request.data.get("new_password")

        if not user.check_password(old_password):
            raise AuthenticationFailed("Invalid Password")

        user.set_password(new_password)
        user.save()

        return Response({"message", "Password changed successfully"})
