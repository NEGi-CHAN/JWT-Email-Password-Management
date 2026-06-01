from django.urls import path

from .views import ChangePasswordView
from .views import PasswordResetView as PRV
from .views import RequestEmailChange as REC
from .views import RequestResetPasswordView as RRP
from .views import VerifyEmailChange as VEC

urlpatterns = [
    path("change-password/", ChangePasswordView.as_view(), name="change-password"),
    path("request-password-reset/", RRP.as_view(), name="password-reset-request"),
    path("reset-password/<uidb64>/<token>/", PRV.as_view(), name="reset-password"),
    path("change-email/", REC.as_view(), name="change-email"),
    path("verify-email/<uidb64>/<token>/", VEC.as_view(), name="verify-email"),
]
