from django.conf import settings
from django.db import models


class Group(models.Model):
    """A class / study group that students belong to."""

    name = models.CharField(max_length=100)
    school_year = models.CharField(max_length=20, blank=True)
    students = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="student_groups",
        blank=True,
    )

    def __str__(self) -> str:
        return self.name


class Event(models.Model):
    """A calendar event (akcia): practice, excursion, workshop, exam, etc."""

    class EventType(models.TextChoices):
        PRACTICE = "PRACTICE", "Prax"
        EXCURSION = "EXCURSION", "Exkurzia"
        WORKSHOP = "WORKSHOP", "Workshop"
        EXAM = "EXAM", "Skúška"
        OTHER = "OTHER", "Iné"

    title = models.CharField(max_length=200)
    event_type = models.CharField(
        max_length=20,
        choices=EventType.choices,
        default=EventType.PRACTICE,
    )
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField(null=True, blank=True)
    location = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    group = models.ForeignKey(
        Group,
        on_delete=models.CASCADE,
        related_name="events",
    )
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="taught_events",
    )
    # Soft "delete": keep the record, mark it cancelled so data is not lost.
    is_cancelled = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("starts_at",)

    def __str__(self) -> str:
        return f"{self.title} ({self.starts_at:%Y-%m-%d %H:%M})"


class AttendanceRecord(models.Model):
    """Attendance and result of one student for one event."""

    class Status(models.TextChoices):
        PRESENT = "PRESENT", "Prítomný"
        ABSENT = "ABSENT", "Neprítomný"
        LATE = "LATE", "Meškanie"
        EXCUSED = "EXCUSED", "Ospravedlnený"

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="attendance",
    )
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="attendance_records",
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PRESENT,
    )
    grade = models.CharField(max_length=10, blank=True)
    note = models.TextField(blank=True)
    recorded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="recorded_attendance",
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("event", "student")

    def __str__(self) -> str:
        return f"{self.student} @ {self.event} — {self.get_status_display()}"
