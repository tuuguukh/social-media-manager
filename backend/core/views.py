from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import ScheduledPost, SocialAccount
from .serializers import ScheduledPostSerializer, SocialAccountSerializer
from .permissions import IsOwner

class SocialAccountViewSet(viewsets.ModelViewSet):
    serializer_class = SocialAccountSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return SocialAccount.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ScheduledPostViewSet(viewsets.ModelViewSet):
    serializer_class = ScheduledPostSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return ScheduledPost.objects.filter(user=self.request.user)

    @action(detail=False, methods=["get"])
    def due(self, request):
        now = timezone.now()
        qs = self.get_queryset().filter(scheduled_for__lte=now, status="scheduled")
        ser = self.get_serializer(qs, many=True)
        return Response(ser.data)
