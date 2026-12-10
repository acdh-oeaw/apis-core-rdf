"""Autocomplete views

These views provide the endpoints for the autocomplete widgets.
Every widget uses two views:
    * one view (AutocompleteSomethingChoices) for showing the autocomplete
    suggestions
    * one view (AutocompleteSomethingChoicesSelect) for returning the selection
    once a suggestion is clicked
"""

from django.contrib.contenttypes.models import ContentType
from django.core.exceptions import BadRequest
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import DetailView, ListView
from django.views.generic.base import TemplateView

from .helpers import (
    create_object_from_string,
    first_member_match,
    generate_search_filter,
    module_paths,
)
from .views import GenericModelMixin, GenericModelPermissionRequiredMixin


class AutocompleteMixin:
    def setup(self, *args, **kwargs):
        super().setup(*args, **kwargs)
        self.fieldname = kwargs.get("fieldname")


class AutocompleteImportChoices(
    GenericModelMixin,
    GenericModelPermissionRequiredMixin,
    AutocompleteMixin,
    TemplateView,
):
    permission_action_required = "view"
    template_name_suffix = "_autocomplete_import_choices"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ct = ContentType.objects.get_for_model(self.model)
        ctx["select_endpoint"] = reverse(
            "apis_core:generic:autocomplete-import-selection", args=[ct, self.fieldname]
        )
        ctx["external"] = []
        if q := self.request.GET.get("q", False):
            queryset_methods = module_paths(
                self.model, path="querysets", suffix="ExternalAutocomplete"
            )
            ExternalAutocomplete = first_member_match(queryset_methods)
            if ExternalAutocomplete:
                ctx["external"].extend(ExternalAutocomplete().get_results(q))
        return ctx


class AutocompleteImportSelection(
    GenericModelMixin, GenericModelPermissionRequiredMixin, TemplateView
):
    permission_action_required = "view"
    template_name_suffix = "_autocomplete_import_selection"

    def post(self, request, *args, **kwargs):
        context = self.get_context_data(post=request.POST)
        return self.render_to_response(context)


class AutocompleteChoicesBase(
    GenericModelMixin, GenericModelPermissionRequiredMixin, AutocompleteMixin, ListView
):
    permission_action_required = "view"
    paginate_by = 10

    def get_queryset(self):
        q = self.request.GET.get("q", "")
        queryset_methods = module_paths(
            self.model, path="querysets", suffix="AutocompleteQueryset"
        )
        queryset = first_member_match(queryset_methods)
        if queryset:
            return queryset(self.model, q)
        return super().get_queryset().filter(generate_search_filter(self.model, q))

    def get_context_data(self):
        ctx = super().get_context_data()
        ctx["fieldname"] = self.fieldname
        ctx["q"] = self.request.GET.get("q", None)
        ctx["external"] = []
        if q := self.request.GET.get("q", False):
            queryset_methods = module_paths(
                self.model, path="querysets", suffix="ExternalAutocomplete"
            )
            ExternalAutocomplete = first_member_match(queryset_methods)
            if ExternalAutocomplete:
                ctx["external"].extend(ExternalAutocomplete().get_results(q))
        return ctx


class AutocompleteSelectChoices(AutocompleteChoicesBase):
    template_name_suffix = "_autocomplete_select_choices"

    def get_context_data(self):
        ctx = super().get_context_data()
        ct = ContentType.objects.get_for_model(self.model)
        ctx["select_endpoint"] = reverse(
            "apis_core:generic:autocomplete-select-selection", args=[ct, self.fieldname]
        )
        return ctx


class AutocompleteSelectSelection(
    GenericModelMixin,
    GenericModelPermissionRequiredMixin,
    DetailView,
):
    """The form field to get injected once an autocomplete suggestion gets selected"""

    permission_action_required = "view"
    template_name_suffix = "_autocomplete_select_selection"

    def get_object(self, queryset=None):
        if pk := self.request.GET.get("pk", None):
            return get_object_or_404(self.get_queryset(), pk=pk)
        if q := self.request.GET.get("q", None):
            return create_object_from_string(self.queryset.model, q, self.request)
        return super().get_object(queryset)


class AutocompleteSelectMultipleChoices(AutocompleteChoicesBase):
    template_name_suffix = "_autocomplete_selectmultiple_choices"

    def get_context_data(self):
        ctx = super().get_context_data()
        ct = ContentType.objects.get_for_model(self.model)
        ctx["select_endpoint"] = reverse(
            "apis_core:generic:autocomplete-selectmultiple-selection",
            args=[ct, self.fieldname],
        )
        return ctx


class AutocompleteSelectMultipleSelection(
    GenericModelMixin, GenericModelPermissionRequiredMixin, ListView
):
    """The form field to get injected once an autocomplete suggestion gets selected"""

    permission_action_required = "view"
    template_name_suffix = "_autocomplete_selectmultiple_selection"

    def get_queryset(self):
        try:
            fieldname = self.request.GET["fieldname"]
        except KeyError:
            raise BadRequest("fieldname argument missing")
        else:
            qs = super().get_queryset()
            ids = []
            if q := self.request.GET.get("q", None):
                newobj = create_object_from_string(self.queryset.model, q, self.request)
                ids.append(str(newobj.pk))
            if existing := self.request.GET.getlist(fieldname):
                ids.extend(existing)
            if toggle := self.request.GET.get("toggle"):
                if toggle in ids:
                    ids.remove(toggle)
                else:
                    ids.append(toggle)
            return qs.filter(pk__in=ids)
