from typing import Any

from django.db import connections
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render

from core.models import Article
from extra.models import Note


def _check_db(alias: str) -> dict[str, Any]:
    """Check database connectivity for the given connection alias."""
    try:
        with connections[alias].cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
        return {
            "ok": True,
            "engine": connections[alias].settings_dict["ENGINE"],
        }
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc)}


def health_check(request: HttpRequest) -> JsonResponse:
    """Return JSON health status for PostgreSQL and MySQL connections."""
    postgres = _check_db("default")
    mysql = _check_db("mysql")
    status_code = 200 if postgres["ok"] and mysql["ok"] else 503
    return JsonResponse(
        {
            "status": "ok" if status_code == 200 else "degraded",
            "databases": {
                "postgresql": postgres,
                "mysql": mysql,
            },
        },
        status=status_code,
    )


def home(request: HttpRequest) -> HttpResponse:
    """Render home page with sample records from both databases."""
    articles = list(Article.objects.all()[:10])
    notes = list(Note.objects.all()[:10])
    return render(
        request,
        "home.html",
        {
            "articles": articles,
            "notes": notes,
            "db_status": {
                "postgresql": _check_db("default"),
                "mysql": _check_db("mysql"),
            },
        },
    )
