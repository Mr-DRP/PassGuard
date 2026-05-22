import json

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import ensure_csrf_cookie

from accounts.decorators import login_required_custom
from .utils import get_strength
from .models import AnalysisHistory


@login_required_custom
@ensure_csrf_cookie
def checker_view(request):
    return render(request, "analyser/checker.html")


@login_required_custom
@require_POST
def analyse_api(request):
    try:
        data = json.loads(request.body)
        password = data.get("password", "")
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    result = get_strength(password)

    if password and len(password) >= 4:
        hint = password[:2] + "_" * (len(password) - 4) + password[-2:]
    elif password:
        hint = "_" * len(password)
    else:
        hint = ""

    if hint:
        AnalysisHistory.objects.create(
            user=request.user,
            password_hint=hint[:10],
            score=result["score"],
            label=result["label"],
            entropy=result["entropy"],
            breached="breach" in result["hibp_result"].lower(),
        )

    return JsonResponse(result)


@login_required_custom
def history_view(request):
    if request.user.role == "admin":
        records = AnalysisHistory.objects.all().select_related("user")[:100]
    else:
        records = AnalysisHistory.objects.filter(user=request.user)[:50]
    return render(request, "analyser/history.html", {"records": records})
