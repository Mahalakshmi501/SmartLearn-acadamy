"""
URL configuration for academy app.
"""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('courses/', views.courses, name='courses'),
    path('services/', views.services, name='services'),
    path('gallery/', views.gallery, name='gallery'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('social-media/', views.social_media, name='social_media'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('career/', views.career, name='career'),
    path('blog/', views.blog, name='blog'),
]
