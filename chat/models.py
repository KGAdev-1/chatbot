from django.db import models

class ChatStat(models.Model):
    message_count = models.IntegerField()
    avg_response_time = models.FloatField()
    created_at = models.DateTimeField()

    def __str__(self):
        return f"Stats: {self.message_count} messages, {self.avg_response_time} avg response time"
