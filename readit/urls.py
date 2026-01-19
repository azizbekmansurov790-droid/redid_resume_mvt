from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('article/', views.article, name='article'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('blog/<int:pk>/', views.details, name='blog_detail'),
]