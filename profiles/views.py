from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import LoginForm


def user_login(request):
    if request.user.is_staff:
        return redirect('/admin/')

    if request.user.is_authenticated:
        return redirect('/')

    message = ''

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(username=cd['username'], password=cd['password'])
            if user is not None:
                if user.is_active:
                    login(request, user)
                    if user.is_staff:
                        return redirect('/admin/')
                    else:
                        return redirect('/')
                else:
                    message = 'Аккаунт отключен'
            else:
                message = 'Неверный логин или пароль'
    else:
        form = LoginForm()

    return render(request, 'profiles/login.html', {'form': form, 'message': message})


def user_logout(request):
    logout(request)
    return redirect('/')