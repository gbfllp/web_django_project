from django.db import models

class Tarefa(models.Model):
    descricao = models.TextField()

    def __str__(self): # método get
        return self.descricao