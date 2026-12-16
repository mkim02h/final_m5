from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Post, Comment


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = 'id username'.split()


class PostSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)

    class Meta:
        model = Post
        fields = 'id author title body created_at updated_at is_published'.split()


class CommentSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = 'id post author body created_at updated_at is_approved'.split()
        read_only_fields = 'post is_approved'.split()
