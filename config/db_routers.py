from typing import Any

from django.db import models


class DualDatabaseRouter:
    mysql_app_label: str = "extra"

    def db_for_read(
        self,
        model: type[models.Model],
        **hints: Any,
    ) -> str:
        """Return database alias used for read operations."""
        if model._meta.app_label == self.mysql_app_label:
            return "mysql"
        return "default"

    def db_for_write(
        self,
        model: type[models.Model],
        **hints: Any,
    ) -> str:
        """Return database alias used for write operations."""
        if model._meta.app_label == self.mysql_app_label:
            return "mysql"
        return "default"

    def allow_relation(
        self,
        obj1: models.Model,
        obj2: models.Model,
        **hints: Any,
    ) -> bool:
        """Allow relations only between objects on the same database."""
        db1 = (
            "mysql"
            if obj1._meta.app_label == self.mysql_app_label
            else "default"
        )
        db2 = (
            "mysql"
            if obj2._meta.app_label == self.mysql_app_label
            else "default"
        )
        return db1 == db2

    def allow_migrate(
        self,
        db: str,
        app_label: str,
        model_name: str | None = None,
        **hints: Any,
    ) -> bool:
        """Allow migrations for ``extra`` only on MySQL, others on default."""
        if app_label == self.mysql_app_label:
            return db == "mysql"
        if db == "mysql":
            return False
        return True
