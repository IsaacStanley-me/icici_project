from django.db import models
from django.conf import settings

class Notification(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='app_notifications')
    message = models.CharField(max_length=255)
    data = models.JSONField(null=True, blank=True)
    unread = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'App Notification'
        verbose_name_plural = 'App Notifications'

    def __str__(self):
        return f"App Notification for {self.user.email}: {self.message[:30]}"
