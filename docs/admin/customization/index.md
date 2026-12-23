# Customization

```{toctree}
:hidden:
detail.md
list.md
createupdate.md
autocomplete.md
import.md
```

{{ project_name }} is designed to be easily customizable. This section describes how
you can customize the views and the templates of the views that are
shipped with {{ project_name }} by injecting classes and methods that are then
automatically used by the generic views. The core of the logic described
here is based on [](#apis_core.generic).
It provides generic CRUD views and API views for all models that are
configured to use it. To make a model use the generic functionality, it
has to inherit from
[](#apis_core.generic.abc.GenericModel). The models in {{ project_name }} that
inherit from [](#apis_core.generic.abc.GenericModel) are:

- [](#apis_core.uris.models.Uri)
- [](#apis_core.entities.models.EntityID) 
- [](#apis_core.relations.models.Relation)
- [](#apis_core.collections.models.SkosCollection)
- [](#apis_core.collections.models.SkosCollectionContentObject)
- [](#apis_core.history.models.APISHistoryTableBase)

The [apis_core.history][] module also
uses the generic views for its models. This means that you can use the
generic views for the historical models of your own ontology. E.g. if
you have a model `Person` in your `your_app.models` module, you can use
the generic views for it. `/apis/your_app.historicalperson/` will be the
URL for the list view of the historical model.
`/apis/api/your_app.historicalperson/` for the API view.

If you want to use the generic app for your own model, simply make your
model inherit from
[](#apis_core.generic.abc.GenericModel).

## Class, method and template lookup

{{ project_name }} tries to find the correct class or method to override the
ones `generic` ships. This is done using
[](#apis_core.generic.helpers.first_member_match). The method does not only
look for possible overrides using the name of the model itself, but also using
all the parent models following the full inheritance chain. So if all your
models inherit from `MyAbstractModel`, you can for example create an override
table for all your models by creating a
`myproject.tables.MyAbstractModelTable`.
