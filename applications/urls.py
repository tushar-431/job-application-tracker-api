from django.urls import path
from . import views

urlpatterns = [
    path(
        'jobs/',
        # views.job_application_list,
        views.JobApplicationListView.as_view(),
        name='job-list'
    ),
    path(
        'jobs/<int:pk>/',
        # views.job_application_detail,
        views.JobApplicationDetailView.as_view(),
        name='job-detail'
    ),
    path(
        'dashboard/', 
        views.dashboard_stats, 
        name='dashboard'
    ),
    path(
        'dashboard/combined/', 
        views.combined_dashboard, 
        name='combined-dashboard'
    ),
    
]