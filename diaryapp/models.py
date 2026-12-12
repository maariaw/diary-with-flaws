from django.db import models
from datetime import date

# Create your models here.
class DiaryPage(models.Model):
    content = models.CharField(max_length=5000)
    date = models.DateField(default=date.today)
    def __str__(self):
        return str("\n" + self.date.strftime("%d.%m.%Y") + "\n" + self.content)
