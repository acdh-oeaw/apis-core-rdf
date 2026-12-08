from django.contrib import messages
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _


class PasswordChangeView(auth_views.PasswordChangeView):
    template_name = "profile/password-change.html"
    success_url = reverse_lazy("apis_core:password-change")

    def form_valid(self, form):
        ret = super().form_valid(form)
        messages.success(
            self.request,
            _("Password for %(user)s changed.").format(user=self.request.user),
        )
        return ret
