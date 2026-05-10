from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from django.shortcuts import render

from messaging.models import Client, Message, Sending, SendAttempt


class HomeView(ListView):
    template_name = "messaging/home.html"

    def get_queryset(self):
        return Sending.objects.filter()


class MessagingListView(ListView):
    model = Sending
    template_name = "messaging/message_list.html"
    context_object_name = "messages"

    def get_queryset(self):
        return Sending.objects.filter()


def sending_count_all(request):
    send_count = Sending.objects.all()
    context = {'send_count': send_count}
    return render(request, 'home.html', context)


def sending_count_sent(request):
    send_count_sent = Sending.objects.filter(status='sent')
    context = {'send_count_sent': send_count_sent}
    return render(request, 'home.html', context)


def client_count_all(request):
    client_count = Client.objects.all()
    context = {'client_count': client_count}
    return render(request, 'home.html', context)
