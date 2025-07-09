
from django.http import JsonResponse
from .models import APIKey

class APIKeySecretMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.protected_paths = [
            '/api/search/logs/',
        ]

    def __call__(self, request):
        
        # Only check API key/secret for POST requests (or modify as needed)
        if request.method == 'POST' and any(request.path.startswith(path) for path in self.protected_paths):
            api_key = request.headers.get('Api-Key')
            api_secret = request.headers.get('Api-Secret')
            
            if not api_key or not api_secret:
                return JsonResponse(
                    {'error': 'API key and secret are required'},
                    status=401
                )

            try:
                api_key_obj = APIKey.objects.get(key=api_key, is_active=True)
            except APIKey.DoesNotExist:
                return JsonResponse(
                    {'error': 'Invalid API key'},
                    status=401
                )

            if api_key_obj.secret != api_secret:
                return JsonResponse(
                    {'error': 'Invalid API secret'},
                    status=401
                )

            # Attach the API key object to the request for later use
            request.api_key_obj = api_key_obj

        return self.get_response(request)