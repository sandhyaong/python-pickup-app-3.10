"""
URL configuration for pickup_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django import views
from django.contrib import admin
from django.urls import path
from booking.views import booking_list
from booking import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', booking_list),
    #   path("", views.booking_list, name="booking_list"),
    # path("create/", views.booking_create, name="booking_create"),
    # path("edit/<int:pk>/", views.booking_update, name="booking_update"),
    # path("delete/<int:pk>/", views.booking_delete, name="booking_delete"),
  path("login/", auth_views.LoginView.as_view(template_name="booking/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    path("", views.booking_list, name="booking_list"),
    path("create/", views.booking_create, name="booking_create"),
    path("edit/<int:pk>/", views.booking_update, name="booking_update"),
    path("delete/<int:pk>/", views.booking_delete, name="booking_delete"),
]