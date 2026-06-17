from django import template

register=template.Library()

@register.filter('swapcase')
def swap(val):
    return val.upper()

