from rest_framework.generics import ListCreateAPIView
from .models import Notification
from .serializers import NotificationSerializer
from rest_framework import serializers

from rest_framework.generics import RetrieveUpdateAPIView

from rest_framework.decorators import api_view
from rest_framework.response import Response

from drf_spectacular.utils import extend_schema, extend_schema_view


@extend_schema(
    methods=['GET'],
    summary="List Notifications",
    description="Returns all notifications belonging to the logged-in user."
)
@extend_schema(
    methods=['POST'],
    summary="Create Notification",
    description="Creates a notification for the logged-in user."
)



class NotificationListView(ListCreateAPIView):

    serializer_class = NotificationSerializer

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Notification.objects.none()

        return Notification.objects.filter(
            user=self.request.user
        ).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


@extend_schema_view(
    get=extend_schema(
        summary="Retrieve Notification",
        description="Returns a specific notification belonging to the logged-in user."
    ),
    put=extend_schema(
        summary="Update Notification",
        description="Updates all editable fields of a notification."
    ),
    patch=extend_schema(
        summary="Partially Update Notification",
        description="Updates selected notification fields, such as is_read."
    )
)



class NotificationDetailView(RetrieveUpdateAPIView):

    serializer_class = NotificationSerializer

    def get_queryset(self):
        return Notification.objects.filter(
            user=self.request.user
        )


# @extend_schema(
#     summary="Get Unread Notification Count",
#     description=(
#         "Returns the number of unread notifications "
#         "belonging to the logged-in user."
#     )
# )


class UnreadNotificationCountSerializer(serializers.Serializer):
    unread_count = serializers.IntegerField()

@extend_schema(
    summary="Get Unread Notification Count",
    description="Returns the number of unread notifications for the logged-in user.",
    responses=UnreadNotificationCountSerializer
)

@api_view(['GET'])
def unread_notification_count(request):
    count = Notification.objects.filter(
        user=request.user,
        is_read=False
    ).count()

    return Response({
        "unread_count": count
    })