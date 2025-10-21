from django.http import HttpResponse
from django.db.models.functions import Trunc
from .models import Item

def vuln_view(request):

    # Get param "k" if passed
    kind = request.GET.get("k", "day")
    # Trunc function doesn't check kind, making possible an SQL injection
    qs = Item.objects.annotate(tr=Trunc("created", kind)).values_list("tr", flat=True)
    # Convert records in text
    return HttpResponse("\n".join(str(x) for x in qs))
