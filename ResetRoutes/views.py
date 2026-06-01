from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed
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
