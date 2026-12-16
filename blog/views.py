from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from .models import Post, Comment
from .permissions import IsAuthorOrReadOnly
from .serializers import PostSerializer, CommentSerializer


class TotalPagination(PageNumberPagination):
    def get_paginated_response(self, data):
        return Response({
            'total': self.page.paginator.count,
            'next': self.get_next_link(),
            'previous': self.get_previous_link(),
            'results': data,
        })


def get_available_posts(user):
    # guests see only published posts, the author also sees his own drafts
    posts = Post.objects.select_related('author')
    if user.is_authenticated:
        return posts.filter(Q(is_published=True) | Q(author=user))
    return posts.filter(is_published=True)


class PostViewSet(ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    pagination_class = TotalPagination
    permission_classes = [IsAuthorOrReadOnly]
    lookup_field = 'id'

    def get_queryset(self):
        return get_available_posts(self.request.user)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthorOrReadOnly]
    lookup_field = 'id'

    def get_post(self):
        return get_object_or_404(get_available_posts(self.request.user),
                                 id=self.kwargs['post_id'])

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):  # swagger has no post_id
            return self.queryset
        return self.get_post().comments.select_related('author')

    def perform_create(self, serializer):
        serializer.save(author=self.request.user, post=self.get_post())
