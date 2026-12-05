
from django.contrib import admin
from django.urls import path

from . import views
from company.views import company_admin


urlpatterns = [
    # Основные страницы
    path('', views.main_page, name='main'),

    path('news/', views.news, name='news'),
    path('management/', views.management, name='management'),
    path('about/', views.about, name='about'),
    path('contacts/', views.contacts, name='contacts'),

    # Регистрация и авторизация
    path('form/', views.register, name='form'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Дополнительные маршруты
    path('news/<path:extra>', views.news, name='news-extra'),
    path('management/<path:extra>', views.management, name='management-extra'),
    path('contacts/<path:extra>', views.contacts, name='contacts-extra'),

    # Админ-панели
    path('admin/', admin.site.urls),
    path('admin-panel/', company_admin, name='company_admin'),
    path('old-admin/', views.admin_panel, name='admin_panel'),
]
