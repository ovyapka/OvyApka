from rest_framework import viewsets

from .models import AttendanceRecord, Event, Group
from .serializers import (
    AttendanceRecordSerializer,
    EventSerializer,
    GroupSerializer,
)

# TODO: add role-based permissions (see ТЗ / README):
#   - who can create/edit/delete events (admin: all, teacher: own groups)
#   - students are read-only
#   - deletion = set is_cancelled, not a hard delete


class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.all().order_by("name")
    serializer_class = GroupSerializer


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.select_related("group", "teacher").all()
    serializer_class = EventSerializer


class AttendanceRecordViewSet(viewsets.ModelViewSet):
    queryset = AttendanceRecord.objects.select_related("event", "student").all()
    serializer_class = AttendanceRecordSerializer

    def perform_create(self, serializer):
        serializer.save(recorded_by=self.request.user)
