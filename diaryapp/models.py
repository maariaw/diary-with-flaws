from django.db import models
from datetime import date
from django.contrib.auth.models import User

# Create your models here.
class DiaryPage(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    date = models.DateField(default=date.today)
    def __str__(self):
        return str("\n" + self.date.strftime("%d.%m.%Y") + "\n" + self.content)
