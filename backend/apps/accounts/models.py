from django.contrib.auth.models import AbstractUser
from django.db import models


class Role(models.TextChoices):
    ADMIN = "ADMIN", "Administrátor"
    TEACHER = "TEACHER", "Učiteľ"
    STUDENT = "STUDENT", "Študent"


class User(AbstractUser):
    """Custom user with a role. One account, one role."""

    role = models.CharField(
        max_length=10,
        choices=Role.choices,
        default=Role.STUDENT,
    )

    @property
    def is_admin(self) -> bool:
        return self.role == Role.ADMIN

    @property
    def is_teacher(self) -> bool:
        return self.role == Role.TEACHER

    @property
    def is_student(self) -> bool:
        return self.role == Role.STUDENT

    def __str__(self) -> str:
        label = self.get_full_name() or self.username
        return f"{label} ({self.get_role_display()})"
