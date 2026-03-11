from .models import Owner


def owner(request):
    owner = Owner.objects.first()
    return {"owner": owner}
