# List views

The list views consist of a
[django-filters](https://django-filter.readthedocs.io)
[filterset](https://django-filter.readthedocs.io/en/stable/ref/filterset.html)
on the left and a [django-tables](https://django-tables2.readthedocs.io/)
[table](https://django-tables2.readthedocs.io/en/latest/pages/api-reference.html#table)
of results on the right side.

The default filterset used is
[](#apis_core.generic.filtersets.GenericFilterSet). You can override the filterset for you models by defining
a custom filterset class in `your_app.filtersets`. The filterset has to
be named `<Modelname>FilterSet`, so if you have a model `Person` in your
app `myproject`, the view looks for the filterset
`myproject.filtersets.PersonFilterSet`. You can inherit from
[](#apis_core.generic.filtersets.GenericFilterSet) and add your customizations.

The default table used is
[](#apis_core.generic.tables.GenericTable).
You can override the table for your models by defining a custom table
class in `your_app.tables`. The table class has to be named
`<Modelname>Table`, so if you have a model `Person` in your app
`myproject`, the view looks for the table class
`myproject.tables.PersonTable`. You can inherit from
[](#apis_core.generic.tables.GenericTable) and add your customizations.
[](#apis_core.generic.tables.GenericTable) also contains a handful of useful [django table
columns](https://django-tables2.readthedocs.io/en/latest/pages/api-reference.html#columns)
that you might want to use.

The base queryset that is used in the list view, which is then filtered
using the django-filters filter, is `model.objects.all()` - but you can
override the queryset by creating a custom queryset for your model in
`your_app.querysets`. The queryset function has to be named
`<Modelname>ListViewQueryset`, so if you have a model `Person` in your
app `myproject`, the view looks for the queryset
`myproject.querysets.PersonListViewQueryset`.

## List view templates

The list view looks for templates using the `_list.html` suffix. It uses
the `generic/generic_list.html` template as fallback, but you can use a
custom template using your model name, so if your model is
`myproject.Person` then you can use the `myproject/person_list.html`
template to override the generic template.
