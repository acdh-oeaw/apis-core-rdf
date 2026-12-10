from django.urls import include, path

from apis_core.generic import autocomplete_views as views

urlpatterns = [
    path(
        "<str:fieldname>/",
        include(
            [
                path(
                    "import/choices",
                    views.AutocompleteImportChoices.as_view(),
                    name="autocomplete-import-choices",
                ),
                path(
                    "import/select",
                    views.AutocompleteImportSelection.as_view(),
                    name="autocomplete-import-selection",
                ),
                path(
                    "select/choices",
                    views.AutocompleteSelectChoices.as_view(),
                    name="autocomplete-select-choices",
                ),
                path(
                    "select/select",
                    views.AutocompleteSelectSelection.as_view(),
                    name="autocomplete-select-selection",
                ),
                path(
                    "selectmultiple/choices",
                    views.AutocompleteSelectMultipleChoices.as_view(),
                    name="autocomplete-selectmultiple-choices",
                ),
                path(
                    "selectmultiple/select",
                    views.AutocompleteSelectMultipleSelection.as_view(),
                    name="autocomplete-selectmultiple-selection",
                ),
            ]
        ),
    )
]
