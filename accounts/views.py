from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import LoginForm, RegisterForm


def register_view(request):
    """Handle new user registration."""
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request,
                f"Welcome, {user.first_name or user.username}! Your account has been created.",
            )
            return redirect("dashboard")
        messages.error(request, "Please correct the errors below.")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


def login_view(request):
    """Handle user login using email or username."""
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = LoginForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(
                request, f"Welcome back, {user.first_name or user.username}!"
            )
            next_url = request.GET.get("next") or request.POST.get("next")
            if next_url and next_url.startswith("/"):
                return redirect(next_url)
            return redirect("dashboard")
        messages.error(request, "Login failed. Please check your credentials.")
    else:
        form = LoginForm(request=request)

    return render(request, "login.html", {"form": form})


@login_required
def logout_view(request):
    """Log the user out (POST preferred for CSRF safety)."""
    if request.method == "POST":
        logout(request)
        messages.info(request, "You have been logged out securely.")
    return redirect("accounts:login")
