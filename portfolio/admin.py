from django.contrib import admin
from django.utils.html import format_html
from .models import Tech_stacks, Portfolio, Owner, PrivacyPolicy, TermsOfService


@admin.register(Tech_stacks)
class TechStacksAdmin(admin.ModelAdmin):
    list_display = ("no", "icon", "name",)
    search_fields = ("name",)


@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = (
        "thumbnail_preview",
        "title",
        "is_public",
        "created_at",
    )

    list_filter = ("is_public",)

    search_fields = (
        "title",
        "description",
    )

    list_editable = ("is_public",)

    ordering = ("-created_at",)

    readonly_fields = ("thumbnail_preview",)

    def thumbnail_preview(self, obj):
        if obj.thumbnail:
            return format_html(
                '<img src="{}" style="height:60px; border-radius:4px;" />',
                obj.thumbnail.url,
            )
        return "—"

    thumbnail_preview.short_description = "サムネイル"


@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not Owner.objects.exists()


@admin.register(PrivacyPolicy)
class PrivacyPolicyAdmin(admin.ModelAdmin):
    list_display = (
        "no",
        "title",
        "description",
    )
    ordering = ("no",)


@admin.register(TermsOfService)
class TermsOfServiceAdmin(admin.ModelAdmin):
    list_display = ("no", "title", "updated_at")
    ordering = ("no",)
