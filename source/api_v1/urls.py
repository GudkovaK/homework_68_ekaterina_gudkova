from django.urls import path
from api_v1 import views

app_name = "api_v1"
urlpatterns = [
    path("articles/", views.ArticleListCreateView.as_view(), name="article-list-create"),
    path("articles/<int:pk>/", views.ArticleView.as_view(), name="article-detail"),
    path("articles/<int:article_pk>/comments/", views.CommentListCreateView.as_view(), name="comment-list-create"),
    path("comments/<int:pk>/", views.CommentView.as_view(), name="comment-detail"),
]