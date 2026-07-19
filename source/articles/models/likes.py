from django.db import models
from django.conf import settings
from articles.models import BaseModel

class ArticleLike(BaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='article_likes',
        verbose_name='Пользователь',
    )
    article = models.ForeignKey(
        "articles.Article",
        on_delete=models.CASCADE,
        related_name='likes',
        verbose_name='Статья',
    )

    class Meta:
        db_table = 'ArticleLike'
        verbose_name='Лайк статьи'
        verbose_name_plural='Лайки статей'
        constraints = [
            models.UniqueConstraint(fields=["user", "article"], name="unique_article_like")
        ]

    def __str__(self):
        return f'{self.user} likes {self.article}'

class CommentLike(BaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comment_likes',
        verbose_name='Пользовател',
    )
    comment = models.ForeignKey(
        "articles.Comment",
        on_delete=models.CASCADE,
        related_name='likes',
        verbose_name='Комментарий',

    )
    class Meta:
        db_table = 'CommentLike'
        verbose_name='Лайк комментария'
        verbose_name_plural='Лайки комментриев'
        constraints = [
            models.UniqueConstraint(fields=["user", "comment"], name="unique_comment_like")
        ]
    def __str__(self):
        return f'{self.user} likes comment {self.comment_id}'