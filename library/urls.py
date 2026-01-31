from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('index/', views.index, name="index"),
    path('about/', views.about, name="about"),
    path('cart/', views.cart, name="cart"),
    path('register/', views.register, name="register"),
    path('adminlogin/', views.adminlogin, name="adminlogin"),
    path("register-list/", views.register_list, name="register_list"),
    path("checkout/", views.checkout, name="checkout"),
    path("sucess/", views.sucess, name="sucess"),
    path('orders/', views.order_list, name='order_list'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path("register-update/<int:id>/", views.register_update, name="register_update"),
    path("register-delete/<int:id>/", views.register_delete, name="register_delete"),


]