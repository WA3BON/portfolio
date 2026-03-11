import os
from django.http import HttpResponseForbidden

ADMIN_ALLOWED_IPS = os.environ.get("ADMIN_ALLOWED_IPS", "*").split(",")


class AdminIPRestrictionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith("/secure-admin-8f3k9a/"):
            ip = request.META.get("HTTP_X_FORWARDED_FOR", "").split(",")[
                0
            ] or request.META.get("REMOTE_ADDR")
            if "*" not in ADMIN_ALLOWED_IPS and ip not in ADMIN_ALLOWED_IPS:
                return HttpResponseForbidden("Access denied")
        return self.get_response(request)
