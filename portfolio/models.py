from django.db import models
from cloudinary.models import CloudinaryField


class Tech_stacks(models.Model):
    no = models.PositiveIntegerField("番号", blank=True, default=1)
    name = models.CharField("使用技術（技術スタック）", max_length=30)
    icon = CloudinaryField("アイコン", folder="skills/", blank=True, null=True)

    class Meta:
        verbose_name = "技術スタック"
        verbose_name_plural = "技術スタック"

    def __str__(self):
        return self.name


class Portfolio(models.Model):
    no = models.PositiveIntegerField("番号", blank=True, default=1)
    title = models.CharField("プロジェクト名", max_length=100)
    thumbnail = CloudinaryField("サムネイル画像", blank=True, null=True)
    icon = CloudinaryField("アイコン", blank=True, null=True)
    description = models.TextField(
        "概要（説明）", help_text="プロジェクトの目的・特徴を1〜2文で記載", blank=True
    )
    background = models.TextField(
        "詳しい開発経緯・開発内容",
        help_text="プロジェクトの開発経緯・特徴を6〜10文で記載",
        blank=True,
    )
    tech_stacks = models.ManyToManyField(
        Tech_stacks,
        max_length=255,
        help_text="例: Django / Tailwind CSS / Alpine.js",
        blank=True,
        related_name="portfolios",
    )
    frontend = models.CharField("フロントエンド", max_length=100, blank=True)
    backend = models.CharField("バックエンド", max_length=100, blank=True)
    infrastructure = models.CharField("インフラ", max_length=100, blank=True)
    database = models.CharField("データベース", max_length=100, blank=True)
    storage = models.CharField("ストレージ", max_length=100, blank=True)
    dns = models.CharField("DNS", max_length=100, blank=True)
    cdn = models.CharField("CDN", max_length=100, blank=True)
    api = models.CharField("API", max_length=100, blank=True)
    cicd = models.CharField("CI/CD", max_length=100, blank=True)
    site_url = models.URLField("本番URL", blank=True)
    github_url = models.URLField("GitHubリポジトリ", blank=True)
    created_at = models.DateField("制作日")
    is_public = models.BooleanField("公開中", default=True)

    class Meta:
        verbose_name = "ポートフォリオ"
        verbose_name_plural = "ポートフォリオ"

    def __str__(self):
        return self.title


class Owner(models.Model):
    name = models.CharField("名前", max_length=100)
    admin_name = models.CharField("管理者名", max_length=100, blank=True)
    address = models.CharField("住所", max_length=100, blank=True)
    title = models.CharField(
        "肩書き", max_length=150, help_text="例: Web Developer / Backend Engineer"
    )
    bio = models.TextField("自己紹介")
    avatar = CloudinaryField("プロフィール画像", folder="owner/", blank=True, null=True)
    email = models.EmailField("メールアドレス", blank=True)
    github = models.URLField("GitHub", blank=True)
    twitter = models.URLField("X / Twitter", blank=True)
    linkedin = models.URLField("LinkedIn", blank=True)
    awslink = models.URLField("AWS", blank=True)
    location = models.CharField("拠点", max_length=100, blank=True)
    logo = CloudinaryField("logo", folder="owner/", blank=True, null=True)
    ogp_image = CloudinaryField(
        "OGP用サムネイル", folder="owner/ogp/", blank=True, null=True
    )
    ogp_title = models.CharField("OGP用タイトル", max_length=200, blank=True)
    ogp_description = models.TextField("OGP用概要", blank=True)
    index_subtitle = models.TextField("インデックスページのサブタイトル", blank=True)
    blog_subtitle = models.TextField(
        "ブログインデックスページのサブタイトル", blank=True
    )
    skill_image = CloudinaryField(
        "スキルページの画像", folder="owner/", blank=True, null=True
    )
    index_image = CloudinaryField(
        "インデックスページの画像", folder="owner/", blank=True, null=True
    )
    Blog_index_image = CloudinaryField(
        "ブログインデックスページの画像", folder="owner/", blank=True, null=True
    )

    class Meta:
        verbose_name = "所有者情報"
        verbose_name_plural = "所有者情報"

    def __str__(self):
        return self.name


class PrivacyPolicy(models.Model):
    no = models.PositiveIntegerField("番号", blank=True, default=1)
    title = models.CharField("タイトル", blank=True, max_length=100)
    description = models.TextField("概要", blank=True)
    updated_at = models.DateTimeField("更新日", auto_now=True)

    class Meta:
        verbose_name = "プライバシーポリシー"
        verbose_name_plural = "プライバシーポリシー"

    def __str__(self):
        return self.title


class TermsOfService(models.Model):
    no = models.PositiveIntegerField("番号", blank=True, default=1)
    title = models.CharField("タイトル", blank=True, max_length=100)
    description = models.TextField("概要", blank=True)
    updated_at = models.DateTimeField("更新日", auto_now=True)

    class Meta:
        verbose_name = "利用規約"
        verbose_name_plural = "利用規約"

    def __str__(self):
        return self.title
