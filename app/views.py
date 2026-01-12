from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm


# 一覧（タイムライン）＋ 検索機能
def timeline(request):
    # 🔍 URL のクエリパラメータから 'q' を取得
    query = request.GET.get('q')

    if query:
        # キーワードが含まれる投稿のみ取得（大文字小文字を区別しない部分一致）
        posts = Post.objects.filter(content__icontains=query).order_by('-created_at')
    else:
        # 通常のタイムライン（全件）
        posts = Post.objects.all().order_by('-created_at')

    return render(request, 'timeline.html', {
        'posts': posts,
        'query': query,   # ← timeline.html で「検索結果」を表示するために渡す
    })


# 詳細
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'post_detail.html', {'post': post})


# 新規作成（ログイン必須）
@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            # まだDBに保存しない
            post = form.save(commit=False)
            # author にログイン中のユーザーをセット
            post.author = request.user
            post.save()
            return redirect('timeline')
    else:
        form = PostForm()
    return render(request, 'post_create.html', {'form': form})


# 編集（ログイン必須 + 作者のみ）
@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)

    # 自分の投稿以外は編集不可
    if post.author != request.user:
        return redirect('timeline')

    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('post_detail', pk=pk)
    else:
        form = PostForm(instance=post)

    return render(request, 'post_edit.html', {'form': form, 'post': post})


# 削除（ログイン必須 + 作者のみ）
@login_required
def post_confirm_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)

    # 自分の投稿以外は削除不可
    if post.author != request.user:
        return redirect('timeline')

    if request.method == 'POST':
        post.delete()
        return redirect('timeline')

    return render(request, 'post_confirm_delete.html', {'post': post})
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView
from django.urls import reverse_lazy

class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')
from rest_framework import generics
from .models import Post
from .serializers import PostSerializer


class PostListAPIView(generics.ListAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
import requests
from django.shortcuts import render

def weather(request):
    lat = 36.53
    lon = 136.68
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

    response = requests.get(url)
    data = response.json()

    context = {
        'temperature': data['current_weather']['temperature'],
        'windspeed': data['current_weather']['windspeed'],
    }
    return render(request, "weather.html", context)
