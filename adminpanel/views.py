from django.contrib import messages
from django.contrib.auth import login, logout
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .decorators import is_staff_user, staff_required, superuser_required
from .forms import LoginForm, RegisterForm


def login_view(request):
    if is_staff_user(request.user):
        return redirect('adminpanel:dashboard')

    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect('adminpanel:dashboard')
    return render(request, 'adminpanel/login.html', {'form': form})


@require_POST
def logout_view(request):
    logout(request)
    return redirect('adminpanel:login')


@superuser_required
def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)   # tạo user nhưng chưa lưu vào database
        user.is_staff = True             # cho phép vào trang quản trị
        user.save()
        messages.success(request, f'Đã thêm quản trị viên {user.username}')
        return redirect('adminpanel:dashboard')
    return render(request, 'adminpanel/register.html', {'form': form})


@staff_required
def dashboard(request):
    return render(request, 'adminpanel/dashboard.html')
