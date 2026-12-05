
from functools import wraps

from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from form.forms import RegistrationForm, LoginForm

from .user_store import (
    authenticate_user,
    create_user,
    email_exists,
    get_public_user,
    username_exists,
)


# =========================
# Защита страниц
# =========================

def site_login_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        username = request.session.get('site_username')

        if get_public_user(username) is None:
            request.session.pop('site_username', None)
            return redirect('login')

        return view_func(request, *args, **kwargs)

    return wrapper


# =========================
# Регистрация
# =========================

def register(request):

    if get_public_user(request.session.get('site_username')):
        return redirect('main')

    form = RegistrationForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():

        username = form.cleaned_data['username']
        email = form.cleaned_data['email']
        password = form.cleaned_data['password']

        if username_exists(username):

            form.add_error(
                'username',
                'Такий логін уже зайнятий.'
            )

        elif email_exists(email):

            form.add_error(
                'email',
                'Ця email-адреса вже зареєстрована.'
            )

        else:

            create_user(username, email, password)

            request.session.cycle_key()
            request.session['site_username'] = username

            messages.success(
                request,
                'Реєстрація успішна. Ви вже увійшли на сайт!'
            )

            return redirect('main')

    return render(request, 'form/form.html', {
        'form': form
    })


# =========================
# Авторизация
# =========================

def login_view(request):

    if get_public_user(request.session.get('site_username')):
        return redirect('main')

    form = LoginForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():

        user = authenticate_user(
            form.cleaned_data['identifier'],
            form.cleaned_data['password']
        )

        if user is None:

            form.add_error(
                None,
                'Неправильний логін/email або пароль.'
            )

        else:

            request.session.cycle_key()
            request.session['site_username'] = user['username']

            messages.success(
                request,
                f"Вітаємо, {user['username']}!"
            )

            return redirect('main')

    return render(request, 'form/login.html', {
        'form': form
    })


# =========================
# Выход из аккаунта
# =========================

@require_POST
def logout_view(request):

    request.session.pop('site_username', None)

    messages.info(
        request,
        'Ви вийшли зі свого облікового запису.'
    )

    return redirect('login')


# =========================
# Страницы сайта
# =========================

@site_login_required
def main_page(request):

    return render(request, 'main.html')


def news(request, extra=None):

    return render(request, 'news/news.html', {
        'extra': extra
    })


def management(request, extra=None):

    return render(request, 'management/management.html', {
        'extra': extra
    })


def about(request, extra=None):

    return render(request, 'about/about.html')


def contacts(request, extra=None):

    return render(request, 'contacts/contacts.html', {
        'extra': extra
    })


# =========================
# Старая админ-панель
# =========================

@staff_member_required(login_url='/admin/login/')
def admin_panel(request):

    return redirect('company_admin')
