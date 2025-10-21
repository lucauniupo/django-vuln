from django.urls import path
from .views import vuln_view

# Mapping endpoint to function
urlpatterns = [
    path('vuln/', vuln_view),
]
