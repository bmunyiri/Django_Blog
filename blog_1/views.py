#Switched to Classbased views
#-----------------------------------------------------
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from .models import Post
from django.urls import reverse_lazy
#from django.shortcuts import render, get_object_or_404

# class based views
class BlogListView(ListView):
    model = Post
    template_name = "blog_1/home.html"
    context_object_name = "posts"


class BlogDetailView(DetailView):
    model = Post
    template_name = "blog_1/post_detail.html"


class BlogCreateView(CreateView):
    model = Post
    template_name = "blog_1/post_new.html"
    fields = ["title", "author", "body"]


class BlogUpdateView(UpdateView):
    model = Post
    template_name = "blog_1/post_edit.html"
    fields = ["title","body"]


class BlogDeleteView(DeleteView):
    model = Post
    template_name = "blog_1/post_delete.html"
    success_url = reverse_lazy("home")





    
# --------------------------------------------------------------------

# functions based views
# def post_list(request):
#     posts = Post.objects.all()
#     return render(request, 'blog_1/home.html', {'posts': posts})

# def post_detail(request, pk):
#     post = get_object_or_404(Post, pk=pk)
#     return render(request, "blog_1/post_detail.html", {"post": post})
