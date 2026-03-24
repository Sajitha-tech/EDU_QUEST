from django.shortcuts import render, redirect
from .forms import SignupForm
from .models import User
from django.contrib import messages, auth
from django.contrib.auth import authenticate, login as auth_login
import random
from django.core.mail import send_mail


def home(request):
    return render(request, 'home.html')


def signup(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            password = form.cleaned_data['password']
            
            # Using set_password which is now available via AbstractUser
            user.set_password(password)
            user.role = "student"
            user.save()

            messages.success(request, "Registration successful! Please login.")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = SignupForm()

    return render(request, 'signup.html', {'form': form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            
            # We can still store role in session if needed for convenience, 
            # but user.role is now available on the user object.
            request.session['role'] = user.role

            if user.role == "admin" or user.is_staff:
                return redirect("dashboard")
            else:
                return redirect("student_dashboard")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


def logout(request):
    auth.logout(request)
    return redirect('home')




def forgot_password(request):

    if request.method == "POST":
        email = request.POST.get("email")

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "Email not registered.")
            return redirect("forgot_password")

        otp = random.randint(100000, 999999)

        request.session["reset_email"] = email
        request.session["reset_otp"] = str(otp)

        send_mail(
            subject="Quiz Management System - Password Reset OTP",
            message=f"""
Hello,

We received a request to reset your password.

Your OTP is: {otp}

Do not share this OTP with anyone.

Quiz Management System
""",
            from_email="your_email@gmail.com",
            recipient_list=[email],
            fail_silently=False,
        )

        messages.success(request, "OTP sent to your email.")
        return redirect("verify_otp")

    return render(request, "forgot_password.html")

def verify_otp(request):

    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        session_otp = request.session.get("reset_otp")

        if entered_otp == session_otp:
            return redirect("reset_password")
        else:
            messages.error(request, "Invalid OTP. Please try again.")

    return render(request, "verify_otp.html")

def reset_password(request):

    if request.method == "POST":
        password = request.POST.get("password")
        confirm = request.POST.get("confirm_password")

        if password != confirm:
            messages.error(request, "Passwords do not match.")
            return redirect("reset_password")

        email = request.session.get("reset_email")

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "User not found.")
            return redirect("forgot_password")

        # Encrypt password
        user.set_password(password)
        user.save()


        request.session.flush()

        messages.success(request, "Password reset successful. Please login.")
        return redirect("login")

    return render(request, "reset_password.html")