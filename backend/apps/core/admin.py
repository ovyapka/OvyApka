from django.contrib import admin

from .models import AttendanceRecord, Event, Group


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ("name", "school_year")
    search_fields = ("name",)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "event_type", "starts_at", "group", "teacher", "is_cancelled")
    list_filter = ("event_type", "is_cancelled", "group")
    search_fields = ("title", "location")


@admin.register(AttendanceRecord)
class AttendanceRecordAdmin(admin.ModelAdmin):
    list_display = ("event", "student", "status", "grade", "updated_at")
    list_filter = ("status",)
