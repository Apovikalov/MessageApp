from django.forms import BooleanField, ImageField, ModelForm
from django.urls import reverse_lazy

from messaging.models import Messaging, Message, RecipientMessaging

class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for fild_name, fild in self.fields.items():
            if isinstance(fild, BooleanField):
                fild.widget.attrs["class"] = "form-check-input"
            elif isinstance(fild, ImageField):
                fild.widget.attrs["class"] = "form-control-file"
            else:
                fild.widget.attrs["class"] = "form-control"



class MessagingForm(StyleFormMixin, ModelForm):
    class Meta:
        model = Messaging
        fields = "__all__"
        success_url = reverse_lazy("messaging:messaging_list")


class RecipientForm(StyleFormMixin, ModelForm):
    class Meta:
        model = RecipientMessaging
        fields = "__all__"
        success_url = reverse_lazy("messaging:recipientmessaging_list")


class MessageForm(StyleFormMixin, ModelForm):
    class Meta:
        model = Message
        fields = "__all__"
        success_url = reverse_lazy("messaging:message_list")