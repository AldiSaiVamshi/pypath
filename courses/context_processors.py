from .models import Phase

def navigation(request):
    return {"nav_phases": Phase.objects.only("number", "title", "slug").order_by("number")}
