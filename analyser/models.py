from django.db import models
from django.conf import settings


class AnalysisHistory(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="analyses",
    )
    password_hint = models.CharField(max_length=10)
    score = models.IntegerField()
    label = models.CharField(max_length=10)
    entropy = models.FloatField()
    breached = models.BooleanField(default=False)
    checked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-checked_at"]

    def __str__(self):
        return f"{self.user.username} - {self.label} ({self.checked_at:%Y-%m-%d})"
