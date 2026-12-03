from rest_framework import serializers

from .models import AttendanceRecord, Event, Group


class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ("id", "name", "school_year", "students")


class EventSerializer(serializers.ModelSerializer):
    event_type_display = serializers.CharField(
        source="get_event_type_display", read_only=True
    )

    class Meta:
        model = Event
        fields = (
            "id",
            "title",
            "event_type",
            "event_type_display",
            "starts_at",
            "ends_at",
            "location",
            "description",
            "group",
            "teacher",
            "is_cancelled",
            "created_at",
        )
        read_only_fields = ("id", "created_at")


class AttendanceRecordSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(
        source="get_status_display", read_only=True
    )

    class Meta:
        model = AttendanceRecord
        fields = (
            "id",
            "event",
            "student",
            "status",
            "status_display",
            "grade",
            "note",
            "recorded_by",
            "updated_at",
        )
        read_only_fields = ("id", "updated_at")
