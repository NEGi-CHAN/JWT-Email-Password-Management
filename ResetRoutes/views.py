from django.conf import settings
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.core.mail import send_mail
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .utils import get_JWT

User = get_user_model()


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

        return Response({"message": "Password changed successfully"})


# Users who forgot their passwords
class RequestResetPasswordView(APIView):
    def post(self, request):
        email = request.data.get("email")
        user = User.objects.filter(email=email).first()
        if user:
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = PasswordResetTokenGenerator().make_token(user)
            reset_link = f"{request.scheme}://{request.get_host()}/{uid}/{token}/"

            # Use this with the site's URL in the .env file
            # reset_link = f"{settings.FRONTEND_URL}/reset-password/{uid}/{token}/"

            send_mail(
                subject="Password Reset",
                message=f"Click here to reset your Password: {reset_link}",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[email],
            )

            return Response({"message": "Password Reset link sent to the email"})
        else:
            return Response({"message": "No user found with the email"})


class PasswordResetView(APIView):
    def post(self, request, uidb64, token):
        try:
            uid = force_str(urlsafe_base64_decode(uidb64))
            user = User.objects.get(pk=uid)
        except:  # noqa: E722
            return Response({"message", "Invalid link"}, status=400)

        if not PasswordResetTokenGenerator().check_token(user, token):
            return Response({"message": "Invalid or expired token"}, status=400)

        new_password = request.data.get("password")
        user.set_password(new_password)

        return Response({"message": "Password changed successfully"})


class RequestEmailChange(APIView):
    def post(self, request):
        new_email = request.data.get("email")

        if User.objects.filter(email=new_email).exists():
            return Response({"message": "Email already exists. Choose another one."})

        user = request.user
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = PasswordResetTokenGenerator().make_token(user)

        verify_link = (
            f"{request.scheme}://{request.get_host()}/verify-email/{uid}/{token}/?email={new_email}"
            # Use this with the site's URL in the .env file
            # reset_link = f"{settings.FRONTEND_URL}/{uid}/{token}/"
        )
        send_mail(
            subject="Email Verification",
            message=f"Click here to reset your Password: {verify_link}",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[new_email],
        )
        return Response({"message": f"Verification link sent to {new_email}"})


class VerifyEmailChange(APIView):
    def get(self, request, uidb64, token):
        new_email = request.query_params.get("email")
        if not new_email:
            return Response({"error": "Email is required"}, status=400)
        try:
            uid = force_str(urlsafe_base64_decode(uidb64))
            user = User.objects.get(pk=uid)
        except:  # noqa: E722
            return Response({"message": "Invalid User"})
        if not PasswordResetTokenGenerator().check_token(user, token):
            return Response({"messaage": "Invalid or expired token"}, status=400)

        user.email = new_email
        user.save()
        return Response({"message": "Your email has been updated successfully"})
