from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.contrib import auth


def registerView(request):
    user_form = UserCreationForm()

    if request.method == 'POST':
        user_form = UserCreationForm(request.POST)

        if user_form.is_valid():
            user_form.save()
            messages.success(request, 'Usuário criado com sucesso.')
            return redirect('accounts:login')
        
        messages.warning(request, 'Revise os dados informados.')

    context = {
        'user_form': user_form,
    }

    return render(
        request,
        'accounts/user_register.html',
        context
    )


def loginView(request):
    user_form = AuthenticationForm()

    if request.method == 'POST':
        user_form = AuthenticationForm(request, request.POST)

        if user_form.is_valid():
            user = user_form.get_user()
            auth.login(request, user)
            messages.success(request, 'Usuário logado com sucesso.')
            return redirect('cars:home')
        
        messages.warning(request, 'Revise os dados informados.')
        
    context = {
        'user_form': user_form,
    }

    return render(
        request,
        'accounts/user_login.html',
        context
    )


def logoutView(request):
    messages.success(request, 'Usuário deslogado com sucesso.')
    auth.logout(request)

    return redirect('cars:home')
