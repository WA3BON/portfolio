from django.db import models
from cloudinary.models import CloudinaryField
from django_ckeditor_5.fields import CKEditor5Field


class BlogCategory(models.Model):
    name = models.CharField("カテゴリ名", max_length=50)
    slug = models.SlugField("スラッグ")

    class Meta:
        verbose_name = "カテゴリー"
        verbose_name_plural = "カテゴリー"

    def __str__(self):
        return self.name


class BlogTag(models.Model):
    name = models.CharField("タグ", max_length=30)

    class Meta:
        verbose_name = "タグ"
        verbose_name_plural = "タグ"

    def __str__(self):
        return self.name


class Blog(models.Model):
    no = models.PositiveIntegerField("番号", blank=True, default=1)
    title = models.CharField("タイトル", max_length=150)
    slug = models.SlugField("スラッグ", unique=True)
    content = CKEditor5Field("本文", config_name="default")
    eyecatch = CloudinaryField("アイキャッチ画像", blank=True, null=True)
    published_at = models.DateTimeField("公開日", null=True, blank=True)
    is_public = models.BooleanField("公開", default=True)
    category = models.ForeignKey(
        BlogCategory,
        verbose_name="カテゴリ",
        on_delete=models.PROTECT,
        related_name="blogs",
    )
    tags = models.ManyToManyField(
        BlogTag, verbose_name="タグ", blank=True, related_name="blogs"
    )

    class Meta:
        verbose_name = "ブログ"
        verbose_name_plural = "ブログ"

    def __str__(self):
        return self.title
