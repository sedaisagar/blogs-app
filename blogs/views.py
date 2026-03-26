from django.shortcuts import render

from blogs.models import Blog

# Create your views here.
def home(request):
    blogs = Blog.objects.all().order_by("-priority")
    return render(request, 'home.html', {'blogs': blogs})

def blog_detail(request, blog_id): # PK -> Primary Key
    blog = Blog.objects.get(pk=blog_id) # Single Blog Object Query
    return render(request, 'blog-detail.html', {'blog': blog})
