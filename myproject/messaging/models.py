from django.db import models


class Client(models.Model):
    email = models.CharField(max_length=50, unique=True, verbose_name='E-mail')
    full_name = models.CharField(max_length=50, verbose_name='ФИО')
    comment = models.TextField(verbose_name='Комментарий')

    def __str__(self):
        return f'{self.email}'

    class Meta:
        verbose_name = 'Получатель'
        verbose_name_plural = 'Получатели'
        ordering = ['email']


class Message(models.Model):
    topic = models.CharField(max_length=50, verbose_name='Тема письма')
    body = models.TextField(verbose_name='Тело письма')

    def __str__(self):
        return f'{self.topic}'

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ['topic']


class Sending(models.Model):

    CREATED = 'created'
    SENT = 'sent'
    FINISHED = 'finished'

    STATUS_CHOICES = [(CREATED, 'Создана'), (SENT, 'Запущена'), (FINISHED, 'Завершена')]

    first_send = models.DateTimeField(verbose_name='Дата и время первой отправки')
    last_send = models.DateTimeField(verbose_name='Дата и время окончательной отправки')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, verbose_name='Статус')
    message = models.ForeignKey(Message, on_delete=models.CASCADE, related_name='sendings')
    clients = models.ManyToManyField(Client)

    def __str__(self):
        return f'{self.first_send}; {self.last_send}'

    class Meta:
        verbose_name = 'Рассылка'
        verbose_name_plural = 'Рассылки'
        ordering = ['first_send']

class SendAttempt(models.Model):

    SUCCESS = 'success'
    FAIL = 'fail'

    STATUS_CHOICES = [(SUCCESS, 'Успешно'), (FAIL, 'Не успешно')]

    attempt_datetime = models.DateTimeField(verbose_name='Дата и время попытки')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, verbose_name='Статус')
    response = models.TextField(verbose_name='Ответ почтового сервера')
    sending = models.ForeignKey(Sending, on_delete=models.CASCADE, related_name='send_attempts')
