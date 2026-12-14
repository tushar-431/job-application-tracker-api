from django.urls import path
from .views import NotificationListView

from .views import NotificationListView, NotificationDetailView, unread_notification_count

urlpatterns = [
    path('', NotificationListView.as_view(), name='notification-list'),
    path(
        '<int:pk>/', 
        NotificationDetailView.as_view(), 
        name='notification-detail'
    ),
    path(
        'unread-count/',
        unread_notification_count,
        name='unread-notification-count'
    ),
]