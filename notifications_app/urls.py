from django.urls import path
from . import views

app_name = 'notifications_app'

urlpatterns = [
    path('list/', views.notifications_list, name='list'),
    path('read/<int:note_id>/', views.mark_read, name='mark_read'),
]
