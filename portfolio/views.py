from django.contrib import messages
from django.views.generic import TemplateView, ListView, DetailView, FormView
from django.urls import reverse_lazy
from django.conf import settings
from portfolio.google.gmail import send_mail_with_gmail
from .models import Owner, Portfolio, PrivacyPolicy, TermsOfService
from blog.models import Blog
from .forms import ContactForm
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from cloudinary.uploader import upload

class IndexView(FormView, TemplateView):
    template_name = "portfolio/index.html"
    form_class = ContactForm
    success_url = reverse_lazy("portfolio:index")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["portfolios"] = (Portfolio.objects.filter(is_public=True).order_by("no"))
        context["featured_blogs"] = (Blog.objects.filter(is_public=True).order_by("no")[:3])
        return context

    def form_valid(self, form):
        name = form.cleaned_data["name"]
        email = form.cleaned_data["email"]
        message = form.cleaned_data["message"]

        owner = Owner.objects.first()
        
        try:
            send_mail_with_gmail(
            to_email=settings.ADMIN_EMAIL,
            subject=f"【{owner.name}】新しいお問い合わせ",
            body=f"お名前: {name}\nメール: {email}\n\n{message}",
            sender_name=owner.name,
            )
        except Exception as e:
            print("Admin mail error:", e)
            
        try:
            send_mail_with_gmail(
                to_email=email,
                subject=f"【{owner.name}】お問い合わせありがとうございます",
                body=(
                    f"{name} 様\n\n"
                    "お問い合わせありがとうございます。\n"
                    "以下の内容で受け付けました。\n\n"
                    f"{message}\n\n"
                    "1~2営業日ほどでご連絡いたします。\n\n"
                    f"{owner.name}"
                    ),
                    sender_name=owner.name
                )
        except Exception as e:
                print("User mail error:", e)

        messages.success(
            self.request,
            "Thank you for your inquiry!"
        )

        return super().form_valid(form)

class PortfolioDetailView(DetailView):
    model = Portfolio
    template_name = "portfolio/portfolio_detail.html"
    context_object_name = "portfolio"

    def get_queryset(self):
        return Portfolio.objects.filter(is_public=True)
    
@csrf_exempt
def ckeditor_upload(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid request"}, status=400)

    if "upload" not in request.FILES:
        return JsonResponse({"error": "No file uploaded"}, status=400)

    file = request.FILES["upload"]

    try:
        result = upload(
            file,
            folder="ckeditor",
            resource_type="image",
        )
        return JsonResponse({
            "url": result["secure_url"]
        })

    except Exception as e:
        return JsonResponse({
            "error": str(e)
        }, status=500)

class PrivacyPolicyView(ListView):
    model = PrivacyPolicy
    template_name = "portfolio/privacy_policy.html"
    context_object_name = "policies"
    ordering = ["no"]  

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["last_policy"] = self.get_queryset().last()
        return context

class TermsOfServiceView(ListView):
    model = TermsOfService
    template_name = "portfolio/terms_of_service.html"
    context_object_name = "terms"
    ordering = ["no"]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["last_term"] = self.get_queryset().last()
        return context