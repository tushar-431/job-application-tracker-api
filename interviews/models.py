from django.db import models
from applications.models import JobApplication


class Interview(models.Model):

    INTERVIEW_TYPES = [
        ('technical', 'Technical'),
        ('hr', 'HR'),
        ('managerial', 'Managerial'),
        ('online', 'Online'),
    ]

    application = models.ForeignKey(
        JobApplication,
        on_delete=models.CASCADE,
        related_name='interviews'
    )

    interview_date = models.DateTimeField()

    interview_type = models.CharField(
        max_length=20,
        choices=INTERVIEW_TYPES
    )

    meeting_link = models.URLField(blank=True)

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.application.company_name} - {self.interview_type}"

    reminder_sent = models.BooleanField(default=False)