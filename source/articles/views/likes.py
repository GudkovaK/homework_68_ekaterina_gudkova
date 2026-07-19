from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views import View

from articles.models import Article, Comment, ArticleLike, CommentLike

class ArticleLikeToggleView(LoginRequiredMixin, View):
    def get(self, request, pk):
        article = get_object_or_404( Article, pk=pk)
        like,created = ArticleLike.objects.get_or_create( user=request.user, article=article)

        if not created:
            like.delete()
            liked = False
        else:
            liked=True

        return JsonResponse({
            'liked':liked,
            "likes_account": article.likes.count(),
        })

class CommentLikeToggleView(LoginRequiredMixin, View):
    def get(self, request, pk):
        comment = get_object_or_404( Comment, pk=pk)
        like,created = CommentLike.objects.get_or_create( user=request.user, comment=comment)

        if not created:
            like.delete()
            liked =False
        else:
            liked = True

        return JsonResponse({
            "liked": liked,
            "likes_count": comment.likes.count(),
        })