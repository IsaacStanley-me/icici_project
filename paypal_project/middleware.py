from django.utils import translation
from django.conf import settings
from django.utils.translation import get_language_from_request

class ForceDefaultLanguageMiddleware:
    """
    Middleware to handle language preferences.
    Respects browser language if available, otherwise falls back to default.
    """
    def __init__(self, get_response):
        self.get_response = get_response
        
    def __call__(self, request):
        # Get language from cookie, session, or browser headers
        language = (
            request.COOKIES.get(settings.LANGUAGE_COOKIE_NAME) or
            get_language_from_request(request) or
            settings.LANGUAGE_CODE
        )
        
        # Ensure the language is in our supported languages
        supported_languages = dict(settings.LANGUAGES).keys()
        if language not in supported_languages:
            language = settings.LANGUAGE_CODE
            
        # Activate the language for this request
        translation.activate(language)
        request.LANGUAGE_CODE = language
        
        # Get the response
        response = self.get_response(request)
        
        # Set language cookie if not already set
        if settings.LANGUAGE_COOKIE_NAME not in request.COOKIES:
            response.set_cookie(
                settings.LANGUAGE_COOKIE_NAME,
                language,
                max_age=settings.LANGUAGE_COOKIE_AGE,
                path=settings.LANGUAGE_COOKIE_PATH,
                domain=settings.LANGUAGE_COOKIE_DOMAIN,
                secure=settings.LANGUAGE_COOKIE_SECURE,
                httponly=settings.LANGUAGE_COOKIE_HTTPONLY,
                samesite=settings.LANGUAGE_COOKIE_SAMESITE,
            )
            
        return response
