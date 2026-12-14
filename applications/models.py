from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class JobApplication(models.Model):

    STATUS_CHOICES = [
        ('applied', 'Applied'),
        ('interview', 'Interview'),
        ('rejected', 'Rejected'),
        ('selected', 'Selected'),
    ]

    user = models.ForeignKey(
            User,
            on_delete=models.CASCADE,
            related_name='applications'
         )
    company_name = models.CharField(max_length=150)

    position = models.CharField(max_length=150)

    job_description = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='applied'
    )

    applied_date = models.DateField(auto_now_add=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.company_name} - {self.position}"