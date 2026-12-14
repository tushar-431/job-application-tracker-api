from rest_framework import serializers
from .models import JobApplication


class JobApplicationSerializer(serializers.ModelSerializer):

    class Meta:
        model = JobApplication
        fields = '__all__'
        read_only_fields = ['user', 'applied_date', 'created_at']

    def validate_company_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError(
                "Company name must contain at least 2 characters."
            )
        return value.strip()

    def validate_position(self, value):
        if len(value.strip())<2:
            raise serializers.ValidationError(
                "position name must contain at least 2 characters."
            )
        return value.strip()