from rest_framework import serializers
from .models import Interview

from django.utils import timezone


class InterviewSerializer(serializers.ModelSerializer):

    company_name = serializers.CharField(
        source='application.company_name',
        read_only=True
    )

    position = serializers.CharField(
        source='application.position',
        read_only=True
    )

    class Meta:
        model = Interview
        fields = '__all__'
        read_only_fields = ['created_at', 'application']

    def validate_interview_date(self, value):
        if (value < timezone.now() ):
            raise serializers.ValidationError(
                "Interview date cannot be in the past."
            )
        return value