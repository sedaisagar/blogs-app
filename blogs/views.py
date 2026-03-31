from django.shortcuts import redirect, render

from blogs.forms import CommentForm
from blogs.models import Blog

from django.contrib import messages

# Create your views here.
def home(request):
    blogs = Blog.objects.all().order_by("-priority")
    return render(request, 'home.html', {'blogs': blogs})

def blog_detail(request, blog_id): # PK -> Primary Key
    blog = Blog.objects.get(pk=blog_id) # Single Blog Object Query
    
    if request.method == "POST":
        form = CommentForm(data = request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your comment has been added successfully.")
        else:
            messages.error(request, f"Issue on adding comment. Please try again.")
        
        return redirect("blog-detail-page", blog_id)
    
    else:
        return render(request, 'blog-detail.html', {'blog': blog})
