from django.db import models

class Message(models.Model):
    # We are explicitly naming the database column "text"
    text = models.CharField(max_length=200)

    def __str__(self):
        return self.text