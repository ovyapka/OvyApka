from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import User
from .serializers import UserSerializer


class UserViewSet(viewsets.ModelViewSet):
    """Users. Managing accounts is an admin task (see TODO: role permissions)."""

    queryset = User.objects.all().order_by("username")
    serializer_class = UserSerializer

    @action(detail=False, methods=["get"])
    def me(self, request):
        """Return the currently logged-in user."""
        return Response(self.get_serializer(request.user).data)
