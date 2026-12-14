from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models.signals import pre_save

from interviews.models import Interview
from .models import Notification
from applications.models import JobApplication


@receiver(post_save, sender=Interview)
def create_interview_notification(sender, instance, created, **kwargs):

    if created:
        Notification.objects.create(
            user=instance.application.user,
            title="New Interview Scheduled",
            message=f"Your {instance.interview_type} interview at "
                    f"{instance.application.company_name} has been scheduled.",
            notification_type="interview"
        )


@receiver(pre_save, sender=JobApplication)
def capture_old_status(sender, instance, **kwargs):

    if instance.pk:
        old_application = JobApplication.objects.get(pk=instance.pk)
        instance._old_status = old_application.status
    else:
        instance._old_status = None

@receiver(post_save, sender=JobApplication)
def create_status_notification(sender, instance, created, **kwargs):

    if not created and instance._old_status != instance.status:

        old_status = dict(JobApplication.STATUS_CHOICES).get(
            instance._old_status
        )

        new_status = dict(JobApplication.STATUS_CHOICES).get(
            instance.status
        )

        Notification.objects.create(
            user=instance.user,
            title="Application Status Updated",
            message=f"Your application at {instance.company_name} "
                    f"changed from {old_status} to {new_status}.",
            notification_type="application"
        )