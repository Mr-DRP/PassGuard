import io
import base64

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

import qrcode

from .forms import RegisterForm, LoginForm, TwoFAForm
from .models import CustomUser
from .decorators import login_required_custom


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            messages.success(request, "Account created! Please log in.")
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
            )
            if user is not None:
                request.session["pre_2fa_user_id"] = user.id
                return redirect("verify_2fa")
            else:
                messages.error(request, "Invalid username or password.")
    else:
        form = LoginForm()
    return render(request, "accounts/login.html", {"form": form})


def verify_2fa_view(request):
    user_id = request.session.get("pre_2fa_user_id")
    if not user_id:
        return redirect("login")

    user = CustomUser.objects.get(id=user_id)

    qr_code_data = None
    if not user.is_2fa_verified:
        qr = qrcode.make(user.get_totp_uri())
        buffer = io.BytesIO()
        qr.save(buffer, format="PNG")
        qr_code_data = base64.b64encode(buffer.getvalue()).decode()

    if request.method == "POST":
        form = TwoFAForm(request.POST)
        if form.is_valid():
            token = form.cleaned_data["token"]
            if user.verify_otp(token):
                login(request, user)
                user.is_2fa_verified = True
                user.save()
                del request.session["pre_2fa_user_id"]
                return redirect("dashboard")
            else:
                messages.error(request, "Invalid 2FA code. Try again.")
    else:
        form = TwoFAForm()

    return render(request, "accounts/verify_2fa.html", {
        "form": form,
        "qr_code_data": qr_code_data,
    })


def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect("login")


@login_required_custom
def dashboard_view(request):
    if request.user.role == "admin":
        users = CustomUser.objects.all()
        return render(request, "dashboard.html", {"users": users, "is_admin": True})
    return render(request, "dashboard.html", {"is_admin": False})
