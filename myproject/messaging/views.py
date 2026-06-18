from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied

from django.urls import reverse_lazy

from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from messaging.forms import MessagingForm, MessageForm, RecipientForm
from messaging.models import Messaging, MessagingAttempt, Message, RecipientMessaging


class IndexView(TemplateView):
    template_name = "messaging/index.html"

    def get_context_data(self, **kwargs):
        context_data = super().get_context_data(**kwargs)
        context_data["title"] = "Главная"
        context_data["count_messaging"] = len(Messaging.objects.all())
        active_messagings_count = Messaging.objects.filter(status="Запущена").count()
        context_data["active_messagings_count"] = active_messagings_count
        unique_clients_count = RecipientMessaging.objects.distinct().count()
        context_data["unique_clients_count"] = unique_clients_count
        return context_data


class MessagingListView(LoginRequiredMixin, ListView):
    model = Messaging

    def get_queryset(self, *args, **kwargs):
        if self.request.user.is_superuser or self.request.user.groups.filter(name="Менеджеры").exists():
            return super().get_queryset()
        elif self.request.user.groups.filter(name="Пользователи").exists():
            return super().get_queryset().filter(owner=self.request.user)
        raise PermissionDenied


class MessagingDetailView(LoginRequiredMixin, DetailView):
    model = Messaging
    form_class = MessagingForm

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        if self.request.user.groups.filter(name="Менеджеры") or self.request.user.is_superuser:
            return self.object
        if self.object.owner != self.request.user and not self.request.user.is_superuser:
            raise PermissionDenied
        return self.object


class MessagingCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Messaging
    form_class = MessagingForm
    success_url = reverse_lazy("messaging:messaging_list")

    def form_valid(self, form):
        recipient = form.save()
        recipient.owner = self.request.user
        recipient.save()
        return super().form_valid(form)

    def test_func(self):
        return self.request.user.groups.filter(name="Пользователи").exists() or self.request.user.is_superuser


class MessagingUpdateView(LoginRequiredMixin, UpdateView):
    model = Messaging
    form_class = MessagingForm
    success_url = reverse_lazy("messaging:messaging_list")

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        if self.object.owner != self.request.user and not self.request.user.is_superuser:
            raise PermissionDenied
        return self.object


class MessagingDeleteView(LoginRequiredMixin, DeleteView):
    model = Messaging
    success_url = reverse_lazy("messaging:messaging_list")

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        if self.object.owner != self.request.user and not self.request.user.is_superuser:
            raise PermissionDenied
        return self.object


class RecipientMessagingListView(LoginRequiredMixin, ListView):
    model = RecipientMessaging

    def get_context_data(self, **kwargs):
        context_data = super().get_context_data(**kwargs)
        context_data["title"] = "Получатели"
        return context_data

    def get_queryset(self, *args, **kwargs):
        if self.request.user.is_superuser or self.request.user.groups.filter(name="Менеджеры"):
            return super().get_queryset()
        elif self.request.user.groups.filter(name="Пользователи"):
            return super().get_queryset().filter(owner=self.request.user)
        raise PermissionDenied


class RecipientMessagingDetailView(LoginRequiredMixin, DetailView):
    model = RecipientMessaging
    form_class = RecipientForm

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        if self.request.user.is_superuser or self.request.user.groups.filter(name="Менеджеры"):
            return self.object
        if self.object.owner != self.request.user and not self.request.user.is_superuser:
            raise PermissionDenied
        return self.object


class RecipientMessagingCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = RecipientMessaging
    form_class = RecipientForm
    success_url = reverse_lazy("messaging:recipientmessaging_list")

    def form_valid(self, form):
        recipient = form.save()
        recipient.owner = self.request.user
        recipient.save()
        return super().form_valid(form)

    def test_func(self):
        return self.request.user.groups.filter(name="Пользователи").exists() or self.request.user.is_superuser


class RecipientMessagingUpdateView(LoginRequiredMixin, UpdateView):
    model = RecipientMessaging
    form_class = RecipientForm
    success_url = reverse_lazy("messaging:recipientmessaging_list")

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        if self.object.owner != self.request.user and not self.request.user.is_superuser:
            raise PermissionDenied
        return self.object


class RecipientMessagingDeleteView(LoginRequiredMixin, DeleteView):
    model = RecipientMessaging
    success_url = reverse_lazy("messaging:recipientmessaging_list")

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        if self.object.owner != self.request.user and not self.request.user.is_superuser:
            raise PermissionDenied
        return self.object


class MessageListView(LoginRequiredMixin, ListView):
    model = Message

    def get_queryset(self, *args, **kwargs):
        if self.request.user.is_superuser:
            return super().get_queryset()
        else:
            raise PermissionDenied


class MessageDetailView(LoginRequiredMixin, DetailView):
    model = Message
    form_class = MessageForm

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        if not self.request.user.is_superuser:
            raise PermissionDenied
        return self.object


class MessageCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Message
    form_class = MessageForm
    success_url = reverse_lazy("messaging:message_list")

    def form_valid(self, form):
        recipient = form.save()
        recipient.owner = self.request.user
        recipient.save()
        return super().form_valid(form)

    def test_func(self):
        return self.request.user.is_superuser


class MessageUpdateView(LoginRequiredMixin, UpdateView):
    model = Message
    form_class = MessageForm
    success_url = reverse_lazy("messaging:message_list")

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        if not self.request.user.is_superuser:
            raise PermissionDenied
        return self.object


class MessageDeleteView(LoginRequiredMixin, DeleteView):
    model = Message
    success_url = reverse_lazy("messaging:message_list")

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        if not self.request.user.is_superuser:
            raise PermissionDenied
        return self.object


class MessagingAttemptCreateView(LoginRequiredMixin, CreateView):
    model = MessagingAttempt

    def form_valid(self, form):
        recipient = form.save()
        recipient.owner = self.request.user
        recipient.save()
        return super().form_valid(form)


class MessagingAttemptListView(LoginRequiredMixin, ListView):
    model = MessagingAttempt

    def get_queryset(self, *args, **kwargs):
        if self.request.user.is_superuser:
            return super().get_queryset()
        elif self.request.user.groups.filter(name="Пользователи").exists():
            return super().get_queryset().filter(owner=self.request.user)
        raise PermissionDenied
