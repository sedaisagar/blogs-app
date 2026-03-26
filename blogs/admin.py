from django.contrib import admin

from blogs.models import Author, Blog, Comment

# Register your models here.
admin.site.register([Blog, Comment,Author])
# admin.site.register(Comment)