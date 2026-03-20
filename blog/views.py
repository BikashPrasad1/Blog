from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Post, Comment
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.utils.text import slugify
from django.core.paginator import Paginator
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import PostSerializer


# HOME
def home(request):
    query = request.GET.get('q')
    posts = Post.objects.all().order_by('-created_at')

    if query:
        posts = posts.filter(title__icontains=query)

    paginator = Paginator(posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'home.html', {'page_obj': page_obj})


# REGISTER
def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        User.objects.create_user(username=username, password=password)
        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, 'register.html')

@login_required
def profile(request):
    profile = request.user.profile
    posts = Post.objects.filter(author=request.user)

    if request.method == "POST":
        profile.bio = request.POST.get('bio')

        if request.FILES.get('profile_pic'):
            profile.profile_pic = request.FILES.get('profile_pic')

        profile.save()

    return render(request, 'profile.html', {
        'profile': profile,
        'posts': posts
    })


# LOGIN
def user_login(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


# LOGOUT
def user_logout(request):
    logout(request)
    return redirect('login')


# CREATE POST
@login_required
def create_post(request):
    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']
        image = request.FILES.get('image')

        Post.objects.create(
            title=title,
            content=content,
            image=image,
            author=request.user
        )
        return redirect('home')

    return render(request, 'create_post.html')


# EDIT POST
@login_required
def edit_post(request, slug):
    post = get_object_or_404(Post, slug=slug)

    if request.user != post.author and not request.user.is_superuser:
        return redirect('home')

    if request.method == "POST":
        post.title = request.POST['title']
        post.content = request.POST['content']

        # update slug if title changes
        post.slug = slugify(post.title)

        if request.FILES.get('image'):
            post.image = request.FILES.get('image')

        post.save()
        return redirect('home')

    return render(request, 'edit_post.html', {'post': post})


# DELETE
@login_required
def delete_post(request, slug):
    post = get_object_or_404(Post, slug=slug)

    if request.user == post.author or request.user.is_superuser:
        post.delete()

    return redirect('home')


# LIKE
@login_required
def like_post(request, slug):
    post = get_object_or_404(Post, slug=slug)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    return redirect('home')


# COMMENT
@login_required
def add_comment(request, slug):
    post = get_object_or_404(Post, slug=slug)

    if request.method == "POST":
        text = request.POST['text']
        Comment.objects.create(post=post, user=request.user, text=text)

    return redirect('post_detail', slug=slug)


# POST DETAIL
def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    comments = post.comments.all().order_by('-created_at')

    return render(request, 'post_detail.html', {
        'post': post,
        'comments': comments
    })


@api_view(['GET'])
def api_posts(request):
    posts = Post.objects.all()
    serializer = PostSerializer(posts, many=True)
    return Response(serializer.data)