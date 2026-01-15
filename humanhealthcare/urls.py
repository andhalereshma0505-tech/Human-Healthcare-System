"""
URL configuration for humanhealthcare project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from django.urls import path
from Hospital import  views
from django.contrib import admin
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('patient/', views.patient, name='patient'),
    path('doctor-registration/', views.doctor_registration, name='doctor_registration'),
    path('appointment/', views.appointment, name='appointment'),
    path('viewappointment/', views.view_appointment, name='viewappointment'),
    path('bill/', views.bill, name='bill'),
    path('success/', views.success, name='success'),
    path('approve/', views.approve_appointment, name='approve_appointment'),
]
