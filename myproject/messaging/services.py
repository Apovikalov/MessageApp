from django.contrib.auth.decorators import login_required
from django.core.cache import cache
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.utils import timezone


from config.settings import CACHE_ENABLE, EMAIL_HOST_USER
from messaging.models import Messaging, MessagingAttempt


def run_messaging(request, pk):
    """Функция запуска рассылки по требованию"""
    messaging = get_object_or_404(Messaging, id=pk)
    for recipient in messaging.recipients.all():
        try:
            messaging.status = Messaging.LAUNCHED
            send_mail(
                subject=messaging.message.subject,
                message=messaging.message.content,
                from_email=EMAIL_HOST_USER,
                recipient_list=[recipient.email],
                fail_silently=False,
            )
            attempts = MessagingAttempt.objects.bulk_create([
                MessagingAttempt(date_attempt=timezone.now(),
                status=MessagingAttempt.STATUS_OK,
                server_response="Email отправлен",
                messaging=messaging),
            ])
        except Exception as e:
            print(f"Ошибка при отправке письма для {recipient.email}: {str(e)}")
            attempts = MessagingAttempt.objects.bulk_create([
                MessagingAttempt(date_attempt=timezone.now(),
                status=MessagingAttempt.STATUS_NOK,
                server_response=str(e),
                messaging=messaging),
            ])
        for attempt in attempts:
            print(attempt.server_response)
    if messaging.end_sending and messaging.end_sending <= timezone.now():
        # Если время рассылки закончилось, обновляем статус на "завершено"
        messaging.status = Messaging.COMPLETED
    messaging.save()
    return redirect("messaging:messaging_list")


def get_messaging_from_cache():
    """Получение данных по рассылкам из кэша, если кэш пуст берем из БД."""
    if not CACHE_ENABLE:
        return Messaging.objects.all()
    key = "messaging_list"
    cache_data = cache.get(key)
    if cache_data is not None:
        return cache_data
    cache_data = Messaging.objects.all()
    cache.set(key, cache_data)
    return cache_data


def get_attempt_from_cache():
    """Получение данных по попыткам из кэша, если кэш пуст берем из БД."""
    if not CACHE_ENABLE:
        return MessagingAttempt.objects.all()
    key = "attempt_list"
    cache_data = cache.get(key)
    if cache_data is not None:
        return cache_data
    cache_data = MessagingAttempt.objects.all()
    cache.set(key, cache_data)
    return cache_data


@login_required
def block_messaging(request, pk):
    messaging = Messaging.objects.get(pk=pk)
    messaging.is_active = {messaging.is_active: False, not messaging.is_active: True}[True]
    messaging.save()
    return redirect(reverse("messaging:messaging_list"))