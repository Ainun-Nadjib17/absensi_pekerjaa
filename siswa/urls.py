from django.urls import path
from . import views

urlpatterns = [
    path('registrasi/', views.registrasi, name='registrasi'),
    path('scan/', views.scan, name='scan'),
    path('absen/<str:data>/', views.absen, name='absen'),
    path("dashboard/", views.dashboard, name="dashboard"),
     path("about/", views.about, name="about"),
    
] 
