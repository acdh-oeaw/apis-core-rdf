from django.urls import path
from django.views.generic import TemplateView

from apis_core.core.views import PasswordChangeView

urlpatterns = [
    path("", TemplateView.as_view(template_name="base.html"), name="apis_index"),
    path(
        "profile/password-change/", PasswordChangeView.as_view(), name="password-change"
    ),
]
