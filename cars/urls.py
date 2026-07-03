from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from cars import views
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

app_name = 'cars'

urlpatterns = [
    path('car/<int:pk>/', views.carView.as_view(), name='car'),
    path('car/update/<int:pk>/', login_required(
        views.carUpdateView.as_view(), 
        login_url='accounts:login'),
        name='update'),
    path('car/delete/<int:pk>/', login_required(
        
        views.CarDeleteView.as_view(),
        login_url='accounts:login'),
        name='delete'),
    path('car/search/', views.searchView.as_view(), name='search'),
    path('car/create/', login_required(
        views.createView.as_view(),
        login_url='accounts:login'),
        name='create'),
    path('', views.homeView.as_view(), name='home'),
]
