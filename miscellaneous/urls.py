from django.urls import path

from miscellaneous.views import contact_page

urlpatterns = [
    path('contact/', contact_page, name='contact'),
]