import json

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import ensure_csrf_cookie

from accounts.decorators import login_required_custom
from .utils import generate_password


@login_required_custom
@ensure_csrf_cookie
def generator_view(request):
    return render(request, "generator/generator.html")


@login_required_custom
@require_POST
def generate_api(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    length = int(data.get("length", 16))
    use_symbols = data.get("symbols", True)
    use_numbers = data.get("numbers", True)
    use_upper = data.get("uppercase", True)

    password = generate_password(length, use_symbols, use_numbers, use_upper)
    return JsonResponse({"password": password})
