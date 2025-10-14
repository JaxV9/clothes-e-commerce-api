from django.http import HttpResponseForbidden
from decouple import config

class OnlyAllowFrontendMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.allowed_origin = config('CORS_ORIGIN_WHITELIST')

    def __call__(self, request):
        origin = request.headers.get("Origin") or request.headers.get("Referer")

        if not origin:
            return HttpResponseForbidden("Access denied")

        if not origin.startswith(self.allowed_origin):
            return HttpResponseForbidden(f"Access denied")

        return self.get_response(request)