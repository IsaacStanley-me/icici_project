from decimal import Decimal
from django.conf import settings

def format_currency(amount, currency=None, request=None):
    """
    Format a number as a currency string based on the user's preferred currency.
    
    Args:
        amount: The amount to format (can be string, int, float, or Decimal)
        currency: Optional currency code (defaults to session currency or EUR)
        request: Optional request object to get currency from session
    """
    # Convert amount to Decimal if it's not already
    if not isinstance(amount, Decimal):
        try:
            amount = Decimal(str(amount))
        except (TypeError, ValueError):
            return str(amount)
    
    # Get currency from session if not provided
    if not currency and request and hasattr(request, 'session'):
        currency = request.session.get('currency', 'EUR')
    
    # Default to EUR if no currency is set
    currency = currency or 'EUR'
    
    # Format the amount based on the currency
    # This is a basic implementation - you might want to use a library like babel for more robust formatting
    if currency == 'EUR':
        return f"{amount:,.2f} €".replace(',', 'X').replace('.', ',').replace('X', '.')
    elif currency == 'USD':
        return f"${amount:,.2f}"
    elif currency == 'GBP':
        return f"£{amount:,.2f}"
    elif currency == 'JPY':
        return f"¥{amount:,.0f}"
    elif currency == 'CHF':
        return f"CHF {amount:,.2f}".replace(',', "'").replace('.', ',').replace("'", '.')
    elif currency == 'CAD':
        return f"C${amount:,.2f}"
    elif currency == 'AUD':
        return f"A${amount:,.2f}"
    elif currency == 'CNY':
        return f"¥{amount:,.2f}"
    elif currency == 'INR':
        return f"₹{amount:,.2f}"
    elif currency == 'SGD':
        return f"S${amount:,.2f}"
    elif currency == 'NZD':
        return f"NZ${amount:,.2f}"
    else:
        # Default format for unknown currencies
        return f"{amount:,.2f} {currency}"
