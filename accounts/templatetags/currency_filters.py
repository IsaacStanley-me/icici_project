from django import template
from ..utils import format_currency

register = template.Library()

@register.filter(name='currency')
def currency(value, currency_code=None):
    """
    Template filter to format a value as a currency.
    Usage: {{ value|currency }} or {{ value|currency:"USD" }}
    """
    if value is None:
        return ""
    return format_currency(value, currency_code, None)
