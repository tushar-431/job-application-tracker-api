from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta

from interviews.models import Interview
from notifications.models import Notification

class Command(BaseCommand):
    help = "Send reminders for interviews scheduled tomorrow"

    def handle(self, *args, **kwargs):

        tomorrow = timezone.localdate() + timedelta(days=1)
        # tomorrow = timezone.datetime(2026, 12, 15).date()

        interviews = Interview.objects.filter(
            interview_date__date=tomorrow,
            reminder_sent=False
        ).select_related('application', 'application__user')

        for interview in interviews:

            Notification.objects.create(
                user=interview.application.user,
                title="Interview Reminder",
                message=(
                    f"You have a {interview.interview_type} interview "
                    f"at {interview.application.company_name} tomorrow."
                ),
                notification_type="reminder"
            )
            interview.reminder_sent = True
            interview.save(update_fields=['reminder_sent'])

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully created {interviews.count()} reminders."
            )
        ) 