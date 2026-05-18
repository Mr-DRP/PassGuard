from django.http import HttpResponseForbidden
from django.shortcuts import redirect
from functools import wraps


def login_required_custom(view_func):
    """Redirects to login if user is not authenticated."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("login")
        return view_func(request, *args, **kwargs)
    return wrapper


def admin_required(view_func):
    """Returns 403 if user is not an admin."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("login")
        if request.user.role != "admin":
            return HttpResponseForbidden("403 Forbidden - Admin access required")
        return view_func(request, *args, **kwargs)
    return wrapper
