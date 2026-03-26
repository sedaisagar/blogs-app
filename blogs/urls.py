from django.urls import path

from blogs.views import blog_detail, home

urlpatterns = [
    path('', home, name='home-page'),
    path('blogs/<str:blog_id>', blog_detail, name='blog-detail-page'),
]