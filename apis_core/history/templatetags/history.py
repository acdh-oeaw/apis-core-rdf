from django import template
from django.utils.safestring import mark_safe
from simple_history.models import ModelChange

from apis_core.utils.helpers import get_html_diff

register = template.Library()


def format_modelchange(modelchange: ModelChange) -> dict:
    old = modelchange.old
    new = modelchange.new
    if isinstance(old, list) and isinstance(new, list):
        fieldname = modelchange.field
        rnew = []
        rold = []
        if new:
            for item in new:
                rnew.append(item.get(fieldname))
        if old:
            for item in old:
                rold.append(item.get(fieldname))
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
