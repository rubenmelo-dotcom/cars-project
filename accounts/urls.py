from django.urls import path, include
from django.conf.urls.static import static
from accounts import views
from django.contrib.auth.decorators import login_required

app_name = 'accounts'

urlpatterns = [
    path('login/', views.loginView, name='login'),
    path('logout/', login_required(
        views.logoutView,
        login_url='accounts:login'),
        name='logout'),
    path('register/', views.registerView, name='register'),
]
