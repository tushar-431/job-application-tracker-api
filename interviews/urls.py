from django.urls import path
from . import views

urlpatterns = [
    path(
        '', 
        views.interview_list, 
        name='interview-list'
    ),
    path(
        '<int:pk>/', 
        views.interview_detail, 
        name='interview-detail'
    ),
    path(
        'stats/', 
         views.interview_stats, 
         name='interview-stats'
    ),
]