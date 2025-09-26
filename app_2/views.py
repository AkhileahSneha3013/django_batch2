from http.client import responses
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate
from django.contrib import messages
from django.http import HttpResponse
from .models import Student
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from .forms import SubscribeForm
from django.conf import settings
# Create your views here.
def home(request):
    return render(request,'home.html')

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.is_superuser:
                return redirect("admin_dashboard")

            elif user.is_staff:
                return redirect("staff_dashboard")

            elif hasattr(user, "student"):
                return redirect("student_dashboard")

            else:
                messages.error(request, "No role assigned to this account")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html",)

def admin_dashboard(request):
    return render(request,'admin_home.html')

def staff_dashboard(request):
    return render(request,'staff_home.html')

@login_required(login_url='/login/')
def student_dashboard(request):
    return render(request,'student_home.html')


def edit_profile(request):
    return render(request,'edit.html')

def user_logout(request):
    logout(request)
    return redirect('home')

def subscribe(request):
    form = SubscribeForm()
    if request.method == 'POST':
        form = SubscribeForm(request.POST)
        if form.is_valid():
            subject = "mail testing"
            message = "Hi, Sending email through django..."
            recipient = form.cleaned_data.get('email')

            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                [recipient],
                fail_silently=False,
            )
            messages.success(request, "Success")
            return redirect('home')

    return render(request, 'email.html', {'form': form})

def set_cookie(request):
    response=HttpResponse("we have set your cookie")
    response.set_cookie("username","Sneha",max_age=3600)
    return response

def get_cookie(request):
    username=request.COOKIES.get("username")
    if username:
        return HttpResponse("welcome back",username)
    else:
        return HttpResponse("No cookie found")

def delete_cookie(request):
    response=HttpResponse("cookie deleted")
    response.delete_cookie("username")
    return response

def sess_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            request.session['username'] = user.username
            messages.success(request, f"Welcome {user.username}")
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "s_login.html")

def user_dashboard(request):
    if not request.user.is_authenticated:
        return redirect("login")
    username = request.session.get("username")
    return render(request, "dashboard.html", {"username": username})

def register(request):
    if request.method == "POST":
        course = request.POST.get("course")
        print(course)
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            Student.objects.create(user=user, course=course)
            return redirect("login")

    form=UserCreationForm()
    return render(request, "register.html",{'form':form})
