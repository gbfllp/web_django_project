from datetime import datetime
from django.db import models

class Tarefa(models.Model):
    descricao = models.TextField()
    email = models.EmailField(default="")
    data = models.DateField(default=datetime.now)

    def __str__(self): # método get
        return self.descricao