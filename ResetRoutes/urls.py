from django.urls import path

from .views import ChangePasswordView
from .views import PasswordResetView as PRV
from .views import RequestResetPasswordView as RRP

urlpatterns = [
    path("change-password/", ChangePasswordView.as_view(), name="change-password"),
    path("request-password-reset/", RRP.as_view(), name="password-reset-request"),
    path("reset-password/<uidb64>/<token>/", PRV.as_view(), name="reset-password"),
]
