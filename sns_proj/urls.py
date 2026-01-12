from django.contrib import admin
from django.urls import path, include
from app import views

urlpatterns = [
    # 管理后台
    path('admin/', admin.site.urls),

    # Django 内置认证系统（登录、登出）
    path('accounts/', include('django.contrib.auth.urls')),

    # 时间线 & 帖子功能
    path('', views.timeline, name='timeline'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/create/', views.post_create, name='post_create'),
    path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
    path('post/<int:pk>/delete/', views.post_confirm_delete, name='post_confirm_delete'),

    # 注册页面
    path('signup/', views.SignUpView.as_view(), name='signup'),

    # API：文章列表
    path('api/posts/', views.PostListAPIView.as_view(), name='post_list_api'),

    # API：天气（你新加的）
    path('api/weather/', views.weather, name='weather'),
]

