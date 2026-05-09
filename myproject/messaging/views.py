from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from django.shortcuts import render

from messaging.models import Client, Message, Sending

class MessagingListView(ListView):
    model = Sending
    template_name = "messaging/message_list.html"
    context_object_name = "messages"

    def get_queryset(self):
        return Sending.objects.filter(is_published=True)
