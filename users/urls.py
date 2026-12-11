from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView
from django.urls import path

from . import views

app_name = 'users'

urlpatterns = [
    path('register/', views.register, name='register'),
    path(
        'login/',
        LoginView.as_view(template_name='users/login.html'),
        name='login',
    ),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('list/', views.participants_list, name='participants_list'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path(
        'change-password/',
        PasswordChangeView.as_view(
            template_name='users/change_password.html',
            success_url='/projects/list/',
        ),
        name='change_password',
    ),
    path('<int:user_id>/', views.user_detail, name='user_detail'),
]
