from django.utils import translation
from django.conf import settings

def language_context(request):
    """Add language and currency information to template context"""
    context = {
        'current_language': translation.get_language(),
        'language_code': translation.get_language(),
    }
    
    # Add currency information
    if hasattr(request, 'session') and 'currency' in request.session:
        context['current_currency'] = request.session['currency']
    else:
        # Default to EUR if not set
        context['current_currency'] = getattr(settings, 'DEFAULT_CURRENCY', 'EUR')
        if hasattr(request, 'session'):
            request.session['currency'] = context['current_currency']
    
    return context