from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='board/login.html'), name='login'),
    path('logout/', views.custom_logout, name='logout'),  # Используем нашу функцию
    path('create/', views.create_advertisement, name='create_advertisement'),
    path('advertisement/<int:pk>/', views.advertisement_detail, name='advertisement_detail'),
    path('my-responses/', views.my_responses, name='my_responses'),
    path('response/<int:response_id>/accept/', views.accept_response, name='accept_response'),
    path('response/<int:response_id>/delete/', views.delete_response, name='delete_response'),
]