# messaging\urls.py
from django.urls import path
from .apps import MessagingConfig
from .views import MessagingListView, HomeView
# , BlogCreateView, BlogDetailView, BlogUpdateView, BlogDeleteView

app_name = MessagingConfig.name

urlpatterns = [
    path("home/", HomeView.as_view(), name="home"),
    path("messaging/", MessagingListView.as_view(), name="message_list"),
    # path("create/", BlogCreateView.as_view(), name="post_create"),
    # path("blog/<int:pk>/", BlogDetailView.as_view(), name="post_detail"),
    # path("blog/edit/<int:pk>/", BlogUpdateView.as_view(), name="post_edit"),
    # path("blog/delete/<int:pk>/", BlogDeleteView.as_view(), name="post_delete"),
]
