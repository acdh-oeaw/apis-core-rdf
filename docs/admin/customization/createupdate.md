# Create and update views

The create and update views use the form
[](#apis_core.generic.forms.GenericModelForm) by default. You can override the form they use by creating
a custom form in `your_app.forms`. The form class has to be named
`<Modelname>Form`, so if you have a model `Person` in your app
`myproject`, the view looks for the form class
`myproject.forms.PersonForm`.

## Create and update view templates

The create and update views look for templates using the `_form.html`
suffix. They use the `generic/generic_form.html` template as fallback,
but you can use a custom template using your model name, so if your
model is `myproject.Person`, you can use the
`myproject/person_form.html` template to override the generic template.
