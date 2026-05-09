from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils.decorators import method_decorator
from django.views import View

from .forms import LoginForm, UserCreateForm, UserUpdateForm
from .models import User


class LoginView(View):
    template_name = 'accounts/login.html'

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('/')
        form = LoginForm(request)
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect(request.GET.get('next', '/'))
        return render(request, self.template_name, {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('accounts:login')


@login_required
def akun_list(request):
    if not request.user.is_admin:
        messages.error(request, 'Akses ditolak.')
        return redirect('/')
    users = User.objects.all().order_by('username')
    return render(request, 'accounts/akun_list.html', {'users': users})


@login_required
def akun_create(request):
    if not request.user.is_admin:
        messages.error(request, 'Akses ditolak.')
        return redirect('/')
    if request.method == 'POST':
        form = UserCreateForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Akun berhasil dibuat.')
            return redirect('accounts:akun_list')
    else:
        form = UserCreateForm()
    return render(request, 'accounts/akun_form.html', {'form': form, 'title': 'Buat Akun'})


@login_required
def akun_update(request, pk):
    if not request.user.is_admin:
        messages.error(request, 'Akses ditolak.')
        return redirect('/')
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Akun berhasil diperbarui.')
            return redirect('accounts:akun_list')
    else:
        form = UserUpdateForm(instance=user)
    return render(request, 'accounts/akun_form.html', {'form': form, 'title': 'Edit Akun'})


@login_required
def akun_delete(request, pk):
    if not request.user.is_admin:
        messages.error(request, 'Akses ditolak.')
        return redirect('/')
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        user.delete()
        messages.success(request, 'Akun berhasil dihapus.')
        return redirect('accounts:akun_list')
    return render(request, 'accounts/akun_confirm_delete.html', {'user': user})
