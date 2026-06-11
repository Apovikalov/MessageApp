from django.contrib import admin

from messaging.models import Messaging, MessagingAttempt, Message, RecipientMessaging
from users.models import User


@admin.register(RecipientMessaging)
class RecipientMessagingAdmin(admin.ModelAdmin):
    list_display = ("id", "fio", "email", "comment", "owner")
    list_filter = ("fio",)
    search_fields = (
        "fio",
        "email",
    )


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "subject",
        "content",
        "owner",
    )
    search_fields = ("subject",)
    list_filter = ("subject",)


@admin.register(Messaging)
class MessagingAdmin(admin.ModelAdmin):
    list_display = ("id", "first_sending", "end_sending", "status", "message", "owner")
    search_fields = ("status",)
    list_filter = ("status",)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "avatar",
        "email",
        "first_name",
        "last_name",
        "middle_name",
        "phone_number",
        "country",
    )
    search_fields = ("email",)
    list_filter = ("email",)


@admin.register(MessagingAttempt)
class MessagingAttemptAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "owner",
        "date_attempt",
        "status",
    )
    search_fields = ("owner",)
    list_filter = ("owner",)
