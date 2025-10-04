from django.urls import path
from .views import ChatAPIView, home

urlpatterns = [
    path('', home, name='home'),
    path('api/chat/', ChatAPIView.as_view(), name='chat-api'),  # AI API
]
