# Import data

The import view uses the form
[](#apis_core.generic.forms.GenericImportForm) by default. You can override the form it uses by creating
a custom form in `your_app.forms`. The form class has to be named
`<ModelName>ImportForm`, so if you have a model `Person` in your app
`myproject`, the view looks for the form class
`myproject.forms.PersonImportForm`.

## Import view template

The import view looks for templates using the `_import.html` suffix. It
uses the `generic/generic_import.html` template as fallback, but you can
use a custom template using your model name, so if your model is
`myproject.Person`, you can use the `myproject/person_import.html`
template to override the generic template.

## Importing data from external resources

{{ project_name }} provides the structure for easily importing data from external
resources. The [](#apis_core.generic.abc.GenericModel) class defines a couple of
core methods for importing data, those being

* [](#apis_core.generic.abc.GenericModel.valid_import_url)
* [](#apis_core.generic.abc.GenericModel.get_data_and_normalized_uri)
* [](#apis_core.generic.abc.GenericModel.fetch_from)
* [](#apis_core.generic.abc.GenericModel.import_from)
* [](#apis_core.generic.abc.GenericModel.import_from_dict_subset)
* [](#apis_core.generic.abc.GenericModel.import_data)

The usual approach is to pass an external URI to `import_from`, which
normalizes the uri. Via a signal, the [](#apis_core.uris) app then checks if
the URI already exists in the database and if so, simply redirects to the model
instance the URI points to; If the URI does not exist, the URI is validated.
This means the `fetch_from` uses the `get_data_and_normalized_uri` methods
to check if its a valid URI and if there is a method definde that can then
wrangle the downloaded data. This is done by checking the `import_definitions`
dict of the model, which contains a mapping between a regex and a method
that takes the uri; this method is expected to return a dict.

### Importing RDF

The entities in [](#apis_core.entities.abc) have import definitions that use
the [](#apis_core.utils.rdf.load_uri_using_path) method to import data from
rdf endpoints. This method uses [TOML](https://toml.io) configuration files
in the `rdfconfigs` folder of the app the model resides in. Those toml files
have three main attributes, which are `filters`, `attributes` and `relations`.

The `filters` attributes are key-value pairs that define filters that
have to match on the input data. Multiple `filters` entries can be
defined; only one of them has to match. Every `filters` entry can
contain multiple key-value pairs, which ALL have to match:

``` toml
[[filters]]
"rdf:type" = "gndo:DifferentiatedPerson"
```

The `attributes` config option lists key-value pairs which map keys
(usually model attributes) to a single SPARQL query or a list of SPARQL
queries. Instead of SPARQL it is also possible to simply write a compact
URI which is then looked up in the graph that results from the data
input:

``` toml
[attributes]
forename = ["gndo:forename", "gndo:preferredNameEntityForThePerson/gndo:forename"]
```

The `relations` config option lists mappings from a natural key of a
relation model to a dict containing a `curie` key with a compact URI or
a list of compact URIs and an `obj` or `subj` key defining the relations
other type (which will be used to import the data from the URI).

``` toml
[relations]
"apis_ontology.starbin" = { curies = "gndo:placeOfDeath", obj = "apis_ontology.place" }
```


