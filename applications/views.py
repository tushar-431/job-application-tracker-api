from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status, serializers

from .models import JobApplication
from .serializers import JobApplicationSerializer

from rest_framework.pagination import PageNumberPagination
from django.db.models import Count, Q

from interviews.models import Interview
from interviews.serializers import InterviewSerializer

from django.utils import timezone

from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from drf_spectacular.utils import extend_schema, extend_schema_view



class DashboardStatsSerializer(serializers.Serializer):
    total_applications = serializers.IntegerField()
    interviews = serializers.IntegerField()
    rejected = serializers.IntegerField()
    selected = serializers.IntegerField()
    applied = serializers.IntegerField()


class InterviewStatsSerializer(serializers.Serializer):
    total_interviews = serializers.IntegerField()
    technical = serializers.IntegerField()
    hr = serializers.IntegerField()
    managerial = serializers.IntegerField()
    online = serializers.IntegerField()

class CombinedDashboardSerializer(serializers.Serializer):
    application_stats = DashboardStatsSerializer()
    interview_stats = InterviewStatsSerializer()
    recent_applications = JobApplicationSerializer(many=True)
    upcoming_interviews = InterviewSerializer(many=True)


@api_view(['GET', 'POST'])
def job_application_list(request):

    if request.method == 'GET':

        # applications = JobApplication.objects.all()
        # applications = JobApplication.objects.filter(
        #     user=request.user
        # )

        # serializer = JobApplicationSerializer(
        #     applications,
        #     many=True
        # )

        # return Response(serializer.data)
        applications = JobApplication.objects.filter(
            user=request.user
        )

        search = request.query_params.get('search')

        if search:
            applications = applications.filter(
                company_name__icontains=search
            )

        status_filter = request.query_params.get('status')

        if status_filter:
            applications = applications.filter(
                status=status_filter
            )

        paginator = PageNumberPagination()
        paginator.page_size = 5

        result_page = paginator.paginate_queryset(
            applications,
            request
        )

        serializer = JobApplicationSerializer(
            result_page,
            many=True
        )

        return paginator.get_paginated_response(serializer.data)
    

    elif request.method == 'POST':

        serializer = JobApplicationSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save(user=request.user)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET', 'PUT','PATCH', 'DELETE'])
def job_application_detail(request, pk):
   
    try:
        application = JobApplication.objects.get(
            pk=pk,
            user=request.user
        )

    except JobApplication.DoesNotExist:
        return Response(
            {"error": "Application not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':

        serializer = JobApplicationSerializer(application)
        return Response(serializer.data)

    elif request.method == 'PUT':

        serializer = JobApplicationSerializer(
            application,
            data=request.data,
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'PATCH':
        serializer = JobApplicationSerializer(
            application,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'DELETE':
        print("error ---------------------------------------------------", application)
        application.delete()
        
        return Response(
            {"message": "Application deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )

@extend_schema(
    summary="Get Application Dashboard Statistics",
    description="Returns application counts for the logged-in user.",
    responses=DashboardStatsSerializer
)


    
@api_view(['GET'])
def dashboard_stats(request):

    if request.method == 'GET':
        result = JobApplication.objects.filter(
            user=request.user
        ).aggregate(
            total_applications=Count('id'),
            interviews=Count('id', filter=Q(status='interview')),
            rejected=Count('id', filter=Q(status='rejected')),
            selected=Count('id', filter=Q(status='selected')),
            applied=Count('id', filter=Q(status='applied'))
            
        )
        return Response(result)


@extend_schema_view(
    get=extend_schema(
        summary="List Job Applications",
        description="Returns all job applications belonging to the logged-in user."
    ),
    post=extend_schema(
        summary="Create Job Application",
        description="Creates a new job application for the logged-in user."
    )
)
    

class JobApplicationListView(ListCreateAPIView):
    serializer_class = JobApplicationSerializer
    filterset_fields = ['status']
    search_fields = ['company_name', 'position']
    ordering_fields = ['created_at', 'applied_date']

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return JobApplication.objects.none()

        return JobApplication.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


@extend_schema_view(
    get=extend_schema(
        summary="Retrieve Job Application",
        description="Returns details of a specific job application."
    ),
    put=extend_schema(
        summary="Update Job Application",
        description="Updates all editable fields of a job application."
    ),
    patch=extend_schema(
        summary="Partially Update Job Application",
        description="Updates selected fields of a job application."
    ),
    delete=extend_schema(
        summary="Delete Job Application",
        description="Deletes a specific job application."
    )
)


class JobApplicationDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = JobApplicationSerializer

    def get_queryset(self):
        return JobApplication.objects.filter(
            user=self.request.user
        )


@extend_schema(
    summary="Get Combined Dashboard",
    description=(
        "Returns application statistics, interview statistics, "
        "recent applications, and upcoming interviews "
        "for the logged-in user."
    ),
    responses=CombinedDashboardSerializer
)



@api_view(['GET'])
def combined_dashboard(request):

    application_stats = JobApplication.objects.filter(
        user=request.user
    ).aggregate(
        total_applications=Count('id'),
        interviews=Count('id', filter=Q(status='interview')),
        rejected=Count('id', filter=Q(status='rejected')),
        selected=Count('id', filter=Q(status='selected')),
        applied=Count('id', filter=Q(status='applied'))
    )

    interview_stats = Interview.objects.filter(
        application__user=request.user
    ).aggregate(
        total_interviews=Count('id'),
        technical=Count('id', filter=Q(interview_type='technical')),
        hr=Count('id', filter=Q(interview_type='hr')),
        managerial=Count('id', filter=Q(interview_type='managerial')),
        online=Count('id', filter=Q(interview_type='online'))
    )

    recent_applications = JobApplication.objects.filter(
        user=request.user
    ).order_by('-created_at')[:5]
    recent_serializer = JobApplicationSerializer(
        recent_applications,
        many=True
    )

    upcoming_interviews = Interview.objects.filter(
        application__user=request.user,
        interview_date__gte=timezone.now()
    ).select_related('application').order_by('interview_date')[:5]
    upcoming_serializer = InterviewSerializer(
        upcoming_interviews,
        many=True
    )
    

    return Response({
        "application_stats": application_stats,
        "interview_stats": interview_stats,
        "recent_applications": recent_serializer.data,
        "upcoming_interviews": upcoming_serializer.data
    })
    