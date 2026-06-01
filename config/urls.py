from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import TokenRefreshView

from ResetRoutes.views import LoginView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", LoginView.as_view(), name="login"),
    path("", include("ResetRoutes.urls")),
    path("refresh-token/", TokenRefreshView.as_view(), name="refresh-token"),
]
