# Autocomplete views

The autocomplete views filter your model instances based on a query
string provided. By default, the autocomplete views use
[](#apis_core.generic.helpers.generate_search_filter) to filter the model queryset. You can override the queryset
by creating a custom queryset for your model in `your_app.querysets`.
The queryset function has to be named `<Modelname>AutocompleteQueryset`,
so if you have a model `Person` in your app `myproject`, the view looks
for the queryset `myproject.querysets.PersonAutocompleteQueryset`.

The results of the autocomplete view can be themed using templates. The
autocomplete view looks for templates using the
`autocomplete_result.html` suffix; if no such template is found, the
string representation of the result is used. The autocomplete view uses
the same template search function as for other templates, so if you have
a model `myproject.Person` then you can use the
`myproject/person_autocomplete_result.html` template.

The results of the autocomplete view can be extended with additional
results coming from another source (an external API or another
queryset). The view looks for this function in `your_app.querysets` and
has to be named `<Modelname>ExternalAutocomplete`, so if you have a
model `Person` in your app `myproject`, the view looks for the function
in `myproject.querysets.PersonExternalAutocomplete`.

Let's say you have an app called `myapp` with the following `models.py`:

``` python
class Person(models.Model):
     name = models.CharField(max_length=255)
```

then the respective autocomplete class should reside in
`myapp.querysets` and has to be called `PersonExternalAutocomplete`.

``` python
class PersonExternalAutocomplete:
    def extract_results(data):
        ... do something with the data
        return data

    def get_results(self, q):
        with urllib.request.urlopen(f"https://some.uri.tld/search?q={q}") as f:
            data = extract_results(json.loads(f.read()))
            return results
        return {}
```

The class has to have a `get_results` method that receives a query as
the first parameter and returns a result in the format the
[django-autocomplete-light](https://django-autocomplete-light.readthedocs.io/)
module uses - a dict with the keys `id`, `text` and `selected_text`.

