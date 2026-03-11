from django.contrib import admin
from django.urls import include, path
from config import settings
from portfolio.views import ckeditor_upload
from django.views.generic.base import RedirectView

urlpatterns = [
    path("secure-admin-8f3k9a/", admin.site.urls),
    path("", include("portfolio.urls", namespace="portfolio")),
    path("blog/", include("blog.urls", namespace="blog")),
    path("ckeditor5/upload/", ckeditor_upload, name="ck_editor_5_upload_file"),
    path(
        "robots.txt",
        RedirectView.as_view(url=settings.STATIC_URL + "config/robots.txt"),
    ),
]

if settings.DEBUG:
    urlpatterns += [
        path("__reload__/", include("django_browser_reload.urls")),
    ]
