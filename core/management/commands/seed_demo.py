from typing import Any

from django.core.management.base import BaseCommand

from core.models import Article
from extra.models import Note


class Command(BaseCommand):
    help = "Seed demo records into PostgreSQL and MySQL"

    def handle(self, *args: Any, **options: Any) -> None:
        """Create sample Article and Note rows if databases are empty."""
        if not Article.objects.exists():
            Article.objects.create(
                title="Hello PostgreSQL",
                body="Основна інформація зберігається в PostgreSQL.",
            )
            self.stdout.write(self.style.SUCCESS("Seeded Article (PostgreSQL)"))
        else:
            self.stdout.write("Article already present")

        if not Note.objects.exists():
            Note.objects.create(
                title="Hello MySQL",
                content="Додаткові дані зберігаються в MySQL.",
            )
            self.stdout.write(self.style.SUCCESS("Seeded Note (MySQL)"))
        else:
            self.stdout.write("Note already present")
