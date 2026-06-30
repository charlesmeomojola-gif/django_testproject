from django.urls import path
from projectapp import views

urlpatterns = [
    path('', views.home),
    path('home', views.home),
    path('about', views.about),
    path('blog', views.blog),
    path('services', views.services),
    path('contact', views.contact),
    path('myusers', views.users),
]
