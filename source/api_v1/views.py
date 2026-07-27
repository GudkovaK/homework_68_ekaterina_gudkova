from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView

from articles.models import Article, Comment
from api_v1.serializers import (
    ArticleSerializer,
    ArticleUpdateSerializer,
    CommentSerializer,
    CommentUpdateSerializer,
)


class ArticleListCreateView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, *args, **kwargs):
        articles = Article.objects.all()
        serializer = ArticleSerializer(articles, many=True)
        return Response(serializer.data, status=200)

    def post(self, request, *args, **kwargs):
        serializer = ArticleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class ArticleView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, pk, *args, **kwargs):
        article = get_object_or_404(Article, pk=pk)
        serializer = ArticleSerializer(article)
        return Response(serializer.data, status=200)

    def put(self, request, pk, *args, **kwargs):
        try:
            article = Article.objects.get(pk=pk )
        except Article.DoesNotExist:
            return Response({'error': 'Article not found'}, status=404)

        serializer = ArticleUpdateSerializer(instance=article, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(ArticleSerializer(article).data, status=200)
        return Response(serializer.errors, status=404)

    def delete(self, request, pk, *args, **kwargs):
        article = get_object_or_404(Article, pk=pk)
        article_pk= article.pk
        article.delete()
        return Response({'id': article_pk}, status=204)


class CommentListCreateView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly ]

    def get(self, request, article_pk, *args, **kwargs):
        article = get_object_or_404(Article, pk=article_pk)
        comments = article.comments.all()
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data, status=200)

    def post(self, request, article_pk, *args, **kwargs):
        article = get_object_or_404(Article, pk=article_pk)
        serializer= CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author=request.user, article=article)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class CommentView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, pk, *args, **kwargs):
        comment = get_object_or_404(Comment, pk=pk)
        serializer = CommentSerializer(comment)
        return Response(serializer.data, status=200)

    def put(self, request, pk, *args, **kwargs):
        comment= get_object_or_404(Comment, pk=pk)
        serializer = CommentUpdateSerializer(instance=comment, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(CommentSerializer(comment).data, status=200)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk, *args, **kwargs):
        comment = get_object_or_404(Comment, pk=pk)
        comment_pk = comment.pk
        comment.delete()
        return Response({'id': comment_pk}, status=204)

# Create your views here.
