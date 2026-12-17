from django import template
from django.utils.safestring import mark_safe
from simple_history.models import ModelChange

from apis_core.utils.helpers import get_html_diff

register = template.Library()


def get_instance_from_oldnew_item(item: list, fieldname: str):
    # if the fieldname is not one of the keys in the change
    # it is possibly a m2m field with a different model name
    # than the fieldname; we therefore try to look up the modelname
    # and use it as the key
    if fieldname not in item:
        for key, value in item.items():
            if hasattr(value, fieldname):
                fieldname = value._meta.get_field(
                    fieldname
                ).related_model._meta.model_name
    return item.get(fieldname)


def format_modelchange(modelchange: ModelChange) -> dict:
    old = modelchange.old
    new = modelchange.new
    if isinstance(old, list) and isinstance(new, list):
        fieldname = modelchange.field
        rnew = []
        rold = []
        if new:
            for item in new:
                rnew.append(get_instance_from_oldnew_item(item, fieldname))
        if old:
            for item in old:
                rold.append(get_instance_from_oldnew_item(item, fieldname))
        old = ", ".join(sorted([str(item) for item in rold]))
        new = ", ".join(sorted([str(item) for item in rnew]))
    return old, new


@register.filter
def get_diff_old(modelchange: ModelChange):
    a, b = format_modelchange(modelchange)
    return mark_safe(get_html_diff(a=a, b=b, show_b=False))


@register.filter
def get_diff_new(modelchange: ModelChange):
    a, b = format_modelchange(modelchange)
    return mark_safe(get_html_diff(a=a, b=b, show_a=False))
