# Detail views

The default detail view templates inherits from the
[genericmodel_single.html](repo:apis_core/generic/templates/generic/genericmodel_single.html)
template.

The default detail view of a [](#apis_core.generic.abc.GenericModel) tries to
provide an overview of a model instance by displaying all the model instance
attributes in a simple table. The default template for displaying the data is
[genericmodel_detail.html](repo:apis_core/generic/templates/generic/genericmodel_detail.html)

This template uses the [](#apis_core.generic.templatetags.generic.model_mro_templates) method
to include the template `<applabel>/partials/<modelname>_card_table.html`, where `<modelname>` resolves
the names of the models in the model resolution order of the model class and the first
match wins. If there is no custom template, it defaults to
[generic/partials/genericmodel_card_table.html](repo:apis_core/generic/templates/generic/partials/genericmodel_card_table.html).

The
[generic/partials/genericmodel_card_table.html](repo:apis_core/generic/templates/generic/partials/genericmodel_card_table.html)
template uses the [](#apis_core.generic.templatetags.generic.modeldict) templatetag to
get a mapping of each model field to its value. The
[](#apis_core.generic.templatetags.generic.modeldict) excludes fields that are
non-editable by default. It also takes a `fields` attribute and an `exclude`
attribute to make the list of displayed attributes more configurable; `fields`
and `exclude` can also be set in the model itself via the `Config` class, as
well as an `include` setting that includes fields even if they are non
editable.

The
[generic/partials/genericmodel_card_table.html](repo:apis_core/generic/templates/generic/partials/genericmodel_card_table.html)
templatetag tries to insert the correct value for every field type, even for
[GenericForeignKey](https://docs.djangoproject.com/en/latest/ref/contrib/contenttypes/#django.contrib.contenttypes.fields.GenericForeignKey)
and
[GenericRelation](https://docs.djangoproject.com/en/latest/ref/contrib/contenttypes/#django.contrib.contenttypes.fields.GenericRelation)
fields.

The mapping of field and field value is then used to lookup a row template for
the field, using
[](#apis_core.generic.templatetags.generic.model_field_template_lookup_list) with the
`table_row` suffix, so it checks if there is a template
`<applabel>/partials/<content_type>_<fieldname>_table_row.html`, then
`generic/partials/default_<fieldtype>_table_row.html` and finally
`generic/partials/default_model_field_table_row.html`.

The
[generic/partials/default_model_field_table_row.html](repo:apis_core/generic/templates/generic/partials/default_model_field_table_row.html)
template then again uses the
[](#apis_core.generic.templatetags.generic.model_field_template_lookup_list)
templatetag, but with the `value` suffix, so it checks if there is a template
`<applabel>/partials/<content_type>_<fieldname>_value.html`, then
`generic/partials/default_<fieldtype>_value.html` and finally
`generic/partials/default_model_field_value.html`. There are [various default
template for different content types](repo:apis_core/generic/templates/generic/partials).

Below the list of attributes, the
[generic/partials/genericmodel_card_table.html](repo:apis_core/generic/templates/generic/partials/genericmodel_card_table.html)
template uses the [](#apis_core.generic.templatetags.generic.app_templates) templatetag
with the `/partials/object_table_suffix.html` suffix to include additional
information from other apps. This means that for every app that ships a
`<applabel>/partials/object_table_suffix.html` template, this template gets included
here.
