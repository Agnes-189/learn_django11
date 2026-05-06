from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    # --- NEW URL ROUTE ---
    path('delete/<int:message_id>/', views.delete_message, name='delete_message'),
]