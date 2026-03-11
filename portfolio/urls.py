from django.urls import path
from .views import IndexView, PortfolioDetailView, PrivacyPolicyView, TermsOfServiceView

app_name = "portfolio"

urlpatterns = [
    path("", IndexView.as_view(), name="index"),
    path("<int:pk>/", PortfolioDetailView.as_view(), name="portfolio_detail"),
    path("privacy-policy/", PrivacyPolicyView.as_view(), name="privacy_policy"),
    path("terms/", TermsOfServiceView.as_view(), name="terms_of_service"),
]
