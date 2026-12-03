from rest_framework.routers import DefaultRouter

from .views import AttendanceRecordViewSet, EventViewSet, GroupViewSet

router = DefaultRouter()
router.register(r"groups", GroupViewSet, basename="group")
router.register(r"events", EventViewSet, basename="event")
router.register(r"attendance", AttendanceRecordViewSet, basename="attendance")

urlpatterns = router.urls
