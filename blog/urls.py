from django.urls import path
from .views import BlogListView, BlogDetailView

app_name = "blog"

urlpatterns = [
    path("", BlogListView.as_view(), name="blog_index"),
    path("category/<slug:category_slug>/", BlogListView.as_view(), name="category_list"),
    path("<slug:slug>/", BlogDetailView.as_view(), name="blog_detail"),
]
