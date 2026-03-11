from django.views.generic import ListView, DetailView
from .models import Blog, BlogCategory


class BlogListView(ListView):
    model = Blog
    template_name = "blog/blog_index.html"
    context_object_name = "blogs"
    ordering = ["-published_at"]

    def get_queryset(self):
        queryset = (
            Blog.objects.filter(is_public=True)
            .select_related("category")
            .order_by("-published_at")
        )
        category_slug = self.kwargs.get("category_slug")

        if category_slug:
            self.category = BlogCategory.objects.get(slug=category_slug)
            queryset = queryset.filter(category=self.category)
        else:
            self.category = None

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = BlogCategory.objects.all()
        context["current_category"] = self.category
        context["featured_blogs"] = Blog.objects.filter(is_public=True).order_by("no")[
            :3
        ]
        return context


class BlogDetailView(DetailView):
    model = Blog
    template_name = "blog/blog_detail.html"
    context_object_name = "blog"
