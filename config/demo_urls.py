from pathlib import Path

from django.conf import settings
from django.http import HttpResponse
from django.urls import include, path
from django.views.decorators.http import require_safe


@require_safe
def demo_version(request):
    version = Path(settings.BASE_DIR, "VERSION_DEMO.txt").read_text(encoding="utf-8").strip()
    response = HttpResponse(version + "\n", content_type="text/plain; charset=utf-8")
    response["Cache-Control"] = "no-store"
    return response


urlpatterns = [
    path("demo-version/", demo_version, name="demo_version"),
    path("", include("config.urls")),
]
