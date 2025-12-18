from django.db import models
from django.contrib.auth.models import User
import json

class Question(models.Model):
    text = models.CharField(max_length=500)
    choices_json = models.TextField()  # Przechowujemy listę jako JSON
    answer = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def set_choices(self, x):
        self.choices_json = json.dumps(x)

    def get_choices(self):
        return json.loads(self.choices_json)

    def __str__(self):
        return self.text