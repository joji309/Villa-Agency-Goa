from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('properties/', views.properties_list, name='properties'),
    path('properties/<slug:slug>/', views.property_detail, name='property_detail'),
    path('contact/', views.contact, name='contact'),
    path('schedule-visit/', views.schedule_visit, name='schedule_visit'),
]
