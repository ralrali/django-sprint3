from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .constants import POSTS_ON_MAIN_PAGE
from .models import Category, Post


def filter_published_posts(post_queryset):
    return post_queryset.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    ).select_related("author", "location", "category")


def index(request):
    post_list = filter_published_posts(Post.objects)[:POSTS_ON_MAIN_PAGE]
    return render(request, "blog/index.html", {"post_list": post_list})


def post_detail(request, id):
    post = get_object_or_404(
        filter_published_posts(Post.objects),
        id=id,
    )
    return render(request, "blog/detail.html", {"post": post})


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )
    post_list = filter_published_posts(category.posts)
    return render(
        request,
        "blog/category.html",
        {"category": category, "post_list": post_list},
    )
