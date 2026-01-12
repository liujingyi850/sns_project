from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    title = models.CharField(max_length=100, default='Untitled', blank=True)
    content = models.TextField(blank=True)        # ← 内容
    author = models.ForeignKey(User, on_delete=models.CASCADE)  # 有作者就保留；没有可以删掉
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
