from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt, csrf_protect
from django.core.exceptions import PermissionDenied


def conditional_csrf_exempt(view_func):
    @csrf_exempt
    def wrapped_view(request, *args, **kwargs):
        if request.method == 'GET':
            return view_func(request, *args, **kwargs)

        api_key = request.META.get('HTTP_X_API_KEY')
        if api_key and api_key == settings.API_KEY:
            return view_func(request, *args, **kwargs)
        try:
            return csrf_protect(view_func)(request, *args, **kwargs)
        except PermissionDenied:
            return JsonResponse({'error': 'CSRF token missing or incorrect'}, status=403)
        except Exception as e:
            return JsonResponse({'error': f'An unexpected error occurred: {e}'}, status=500)

    return wrapped_view
