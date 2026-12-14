from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status, serializers

from .models import Interview
from .serializers import InterviewSerializer
from applications.models import JobApplication

from rest_framework.pagination import PageNumberPagination
from django.shortcuts import get_object_or_404

from django.db.models import Count, Q

from drf_spectacular.utils import extend_schema


class InterviewStatsResponseSerializer(serializers.Serializer):
    total_interviews = serializers.IntegerField()
    technical = serializers.IntegerField()
    hr = serializers.IntegerField()
    managerial = serializers.IntegerField()
    online = serializers.IntegerField()

class PaginatedInterviewSerializer(serializers.Serializer):
    count = serializers.IntegerField()
    next = serializers.URLField(allow_null=True)
    previous = serializers.URLField(allow_null=True)
    results = InterviewSerializer(many=True)



@extend_schema(
    methods=['GET'],
    operation_id="interviews_list",
    summary="List Interviews",
    description=(
        "Returns interviews belonging to the logged-in user. "
        "Supports filtering by interview_type, ordering by interview_date, "
        "and pagination."
    ),
    responses=PaginatedInterviewSerializer
)
@extend_schema(
    methods=['POST'],
    summary="Schedule Interview",
    description=(
        "Schedules an interview for one of the logged-in user's "
        "job applications."
    ),
    request=InterviewSerializer,
    responses=InterviewSerializer
)



@api_view(['GET', 'POST'])
def interview_list(request):

    if request.method == 'GET':

        interviews = Interview.objects.filter(
            application__user=request.user
        )

        interview_type = request.query_params.get('interview_type')

        if interview_type:
            interviews = interviews.filter(interview_type=interview_type)

        ordering = request.query_params.get('ordering')

        if ordering == 'interview_date':
            interviews = interviews.order_by('interview_date')

        elif ordering == '-interview_date':
            interviews = interviews.order_by('-interview_date')

        paginator = PageNumberPagination()
        paginated_interviews = paginator.paginate_queryset(
            interviews, request
        )

        serializer = InterviewSerializer(
            paginated_interviews, many=True
        )

        return paginator.get_paginated_response(serializer.data)

    elif request.method == 'POST':

        application_id = request.data.get('application')

        try:
            application = JobApplication.objects.get(
                id=application_id,
                user=request.user
            )

        except JobApplication.DoesNotExist:
            return Response(
                {"error": "Application not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = InterviewSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(application=application)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        application.status = 'interview'
        application.save()

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


@extend_schema(
    methods=['GET'],
    operation_id="interview_detail",
    summary="Retrieve Interview",
    description="Returns details of a specific interview belonging to the logged-in user.",
    responses=InterviewSerializer
)
@extend_schema(
    methods=['PUT'],
    summary="Update Interview",
    description="Updates all editable fields of an interview.",
    request=InterviewSerializer, responses=InterviewSerializer
)
@extend_schema(
    methods=['PATCH'],
    summary="Partially Update Interview",
    description="Updates selected fields of an interview.",
    request=InterviewSerializer, responses=InterviewSerializer
)
@extend_schema(
    methods=['DELETE'],
    summary="Delete Interview",
    description="Deletes a specific interview.",
    responses=None
)
    

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def interview_detail(request, pk):

    interview = get_object_or_404(
        Interview,
        id=pk,
        application__user=request.user
    )

    if request.method == 'GET':
        serializer = InterviewSerializer(interview)
        return Response(serializer.data)

    elif request.method in ['PUT', 'PATCH']:
        serializer = InterviewSerializer(
            interview,
            data=request.data,
            partial=request.method == 'PATCH'
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'DELETE':
        interview.delete()
        return Response(
            {"message": "Interview deleted successfully."},
            status=status.HTTP_200_OK
        )


@extend_schema(
    summary="Get Interview Statistics",
    description=(
        "Returns the total number of interviews and "
        "counts for technical, HR, managerial, and online interviews."
    ),
    responses=InterviewStatsResponseSerializer
)
    

@api_view(['GET'])
def interview_stats(request):
    result = Interview.objects.filter(
        application__user=request.user
    ).aggregate(
        total_interviews=Count('id'),
        technical=Count('id', filter=Q(interview_type='technical')),
        hr=Count('id', filter=Q(interview_type='hr')),
        managerial=Count('id', filter=Q(interview_type='managerial')),
        online=Count('id', filter=Q(interview_type='online'))
    )

    return Response(result)