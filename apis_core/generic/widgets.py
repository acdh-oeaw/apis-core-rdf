from django.forms.widgets import Select, SelectMultiple
from django.urls import reverse_lazy


class AutocompleteMixin:
    def __init__(self, model, attrs=None):
        self.model = model
        super().__init__(attrs)


class AutocompleteSelect(AutocompleteMixin, Select):
    template_name = "widgets/autocomplete_select.html"

    class Media:
        css = {"all": ["css/widgets/autocomplete.css"]}

    def get_context(self, name, value, attrs):
        ctx = super().get_context(name, value, attrs)
        ctx["widget"]["url"] = reverse_lazy(
            "apis_core:generic:autocomplete-select-choices",
            args=[self.model, name],
        )
        ctx["widget"]["value"] = ""
        if value:
            try:
                value = self.model.objects.get(pk=value)
            except self.model.DoesNotExist:
                value = self.model.objects.none()
            ctx["widget"]["value"] = value
        return ctx


class AutocompleteSelectMultiple(AutocompleteMixin, SelectMultiple):
    template_name = "widgets/autocomplete_select_multiple.html"

    class Media:
        css = {
            "all": [
                "css/widgets/autocomplete.css",
                "css/widgets/autocomplete_multiselect.css",
            ]
        }

    def get_context(self, name, value, attrs):
        ctx = super().get_context(name, value, attrs)
        ctx["widget"]["url"] = reverse_lazy(
            "apis_core:generic:autocomplete-selectmultiple-choices",
            args=[self.model, name],
        )
        ctx["widget"]["value"] = []
        if value:
            ctx["widget"]["value"] = self.model.objects.filter(pk__in=value)
        return ctx


class AutocompleteImport(AutocompleteMixin, Select):
    template_name = "widgets/autocomplete_import.html"

    class Media:
        css = {"all": ["css/widgets/autocomplete.css"]}

    def get_context(self, name, value, attrs):
        ctx = super().get_context(name, value, attrs)
        ctx["widget"]["value"] = value
        ctx["widget"]["url"] = reverse_lazy(
            "apis_core:generic:autocomplete-import-choices",
            args=[self.model, name],
        )
        return ctx
