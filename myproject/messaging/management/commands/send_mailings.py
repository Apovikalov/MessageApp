from django.core.mail import send_mail
from django.core.management import BaseCommand
from django.utils import timezone

from config.settings import EMAIL_HOST_USER
from messaging.models import Messaging, MessagingAttempt


class Command(BaseCommand):
    help = "Отправка почтовых отправлений получателям"

    def handle(self, *args, **kwargs):
        mailings = Messaging.objects.filter(status__in=[Messaging.CREATED, Messaging.LAUNCHED])
        for mailing in mailings:
            for recipient in mailing.recipients.all():
                try:
                    send_mail(
                        mailing.message.subject,
                        mailing.message.content,
                        from_email=EMAIL_HOST_USER,
                        recipient_list=[recipient.email],
                        fail_silently=False,
                    )
                    MessagingAttempt.objects.create(
                        date_attempt=timezone.now(),
                        status=MessagingAttempt.STATUS_OK,
                        server_response="Email отправлен",
                        messaging=mailing,
                    )
                    print(f"Сообщение {mailing.message.subject} успешно отправлено на  {recipient.email}")
                except Exception as e:
                    MessagingAttempt.objects.create(
                        date_attempt=timezone.now(),
                        status=MessagingAttempt.STATUS_NOK,
                        server_response=str(e),
                        messaging=mailing,
                    )
                    print(str(e))
            mailing.save()
