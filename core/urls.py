from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Authentication
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),

    # Dashboard & Vehicles
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-vehicle/', views.add_vehicle, name='add_vehicle'),

    # Products & Services
    path('products/', views.product_list, name='products'),
    path('services/', views.service_list, name='services'),
    path('book-service/<int:id>/', views.book_service, name='book_service'),




    path('', views.home, name='home'),
    path('book-service/<int:id>/', views.book_service, name='book_service'),
    path('products/', views.product_list, name='products'),
    path('services/', views.service_list, name='services'),
    # ... other URLs



    # Forum
    path('forum/', views.forum, name='forum'),
    path('add-post/', views.add_post, name='add_post'),
]

# from django.contrib.auth import views as auth_views

# path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
