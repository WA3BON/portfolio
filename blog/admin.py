from django.contrib import admin
from django.utils.html import format_html
from .models import Blog, BlogCategory, BlogTag


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = (
        "no",
        "title",
        "category",
        "is_public",
        "published_at",
        "eyecatch_preview",
    )

    list_filter = (
        "category",
        "tags",
        "is_public",
        "published_at",
    )

    search_fields = (
        "title",
        "content",
    )

    prepopulated_fields = {"slug": ("title",)}

    ordering = ("-published_at",)

    readonly_fields = ("eyecatch_preview",)

    filter_horizontal = ("tags",)

    fieldsets = (
        (
            "基本情報",
            {
                "fields": (
                    "no",
                    "title",
                    "slug",
                    "category",
                    "tags",
                    "is_public",
                    "published_at",
                )
            },
        ),
        ("本文", {"fields": ("content",)}),
        (
            "画像",
            {
                "fields": (
                    "eyecatch",
                    "eyecatch_preview",
                )
            },
        ),
    )

    def eyecatch_preview(self, obj):
        if obj.eyecatch:
            return format_html(
                '<img src="{}" style="max-height: 120px;" />', obj.eyecatch.url
            )
        return "未設定"

    eyecatch_preview.short_description = "アイキャッチ"


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "slug",
    )
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(BlogTag)
class BlogTagAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
