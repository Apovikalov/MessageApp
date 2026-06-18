from django.urls import path
from django.views.decorators.cache import cache_page



from messaging.apps import MessagingConfig
from messaging.services import block_messaging, run_messaging
from messaging.views import (
    IndexView,
    MessagingAttemptListView,
    MessagingCreateView,
    MessagingDeleteView,
    MessagingDetailView,
    MessagingListView,
    MessagingUpdateView,
    MessageCreateView,
    MessageDeleteView,
    MessageDetailView,
    MessageListView,
    MessageUpdateView,
    RecipientMessagingCreateView,
    RecipientMessagingDeleteView,
    RecipientMessagingDetailView,
    RecipientMessagingListView,
    RecipientMessagingUpdateView,
)

app_name = MessagingConfig.name

urlpatterns = [
    path("index/", IndexView.as_view(), name="index"),
    path("messaging/", cache_page(1)(MessagingListView.as_view()), name="messaging_list"),
    path(
        "messaging/<int:pk>/detail/",
        cache_page(60)(MessagingDetailView.as_view()),
        name="messaging_detail",
    ),
    path("messaging/new/", MessagingCreateView.as_view(), name="messaging_form"),
    path("messaging/<int:pk>/edit/", MessagingUpdateView.as_view(), name="messaging_update"),
    path("messaging/<int:pk>/delete/", MessagingDeleteView.as_view(), name="messaging_confirm_delete"),
    path("messaging/<int:pk>/run_messaging/", run_messaging, name="run_messaging"),
    path("block_messaging/<int:pk>", block_messaging, name="block_messaging"),
    path(
        "recipientmessaging/",
        cache_page(1)(RecipientMessagingListView.as_view()),
        name="recipientmessaging_list",
    ),
    path(
        "recipientmessaging/<int:pk>/detail/",
        cache_page(60)(RecipientMessagingDetailView.as_view()),
        name="recipientmessaging_detail",
    ),
    path(
        "recipientmessaging/new/",
        RecipientMessagingCreateView.as_view(),
        name="recipientmessaging_form",
    ),
    path(
        "recipientmessaging/<int:pk>/edit/",
        RecipientMessagingUpdateView.as_view(),
        name="recipientmessaging_update",
    ),
    path(
        "recipientmessaging/<int:pk>/delete/",
        RecipientMessagingDeleteView.as_view(),
        name="recipientmessaging_confirm_delete",
    ),
    path("message/", cache_page(60)(MessageListView.as_view()), name="message_list"),
    path(
        "message/<int:pk>/detail/",
        cache_page(60)(MessageDetailView.as_view()),
        name="message_detail",
    ),
    path("message/new/", MessageCreateView.as_view(), name="message_form"),
    path("message/<int:pk>/edit/", MessageUpdateView.as_view(), name="message_update"),
    path("message/<int:pk>/delete/", MessageDeleteView.as_view(), name="message_confirm_delete"),
    path("attempt/", cache_page(60)(MessagingAttemptListView.as_view()), name="messagingattempt_list"),
]
