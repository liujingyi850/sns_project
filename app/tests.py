from django.test import TestCase
from django.contrib.auth.models import User
from .models import Post

class PostModelTest(TestCase):
    def test_str_representation(self):
        user = User.objects.create_user(username="testuser", password="password123")
        post = Post.objects.create(author=user, title="Hello", content="This is a test post.")

        self.assertEqual(str(post), "Hello")
