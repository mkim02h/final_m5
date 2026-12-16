from django.urls import path
from . import views
from .constants import LIST_CREATE, RETRIEVE_UPDATE_DESTROY, UPDATE_DESTROY

urlpatterns = [
    path('', views.PostViewSet.as_view(LIST_CREATE)),
    path('<int:id>/', views.PostViewSet.as_view(RETRIEVE_UPDATE_DESTROY)),
    path('<int:post_id>/comments/', views.CommentViewSet.as_view(LIST_CREATE)),
    path('<int:post_id>/comments/<int:id>/', views.CommentViewSet.as_view(UPDATE_DESTROY)),
]
