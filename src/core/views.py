
from django.shortcuts import render
from projects.models import Project
from posts.models import Post


def home(request):
    projects = Project.objects.filter(
        is_published=True
    )

    posts = Post.objects.filter(
        is_published=True
    )[:6]

    context = {
        'projects': projects,
        'posts': posts,
    }

    return render(request, 'home.html', context)
