from django.db import models
from app_usuarios.models import Usuario
from app_oficinas.models import Oficina

class Presenca(models.Model):
    aluno = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    oficina = models.ForeignKey(Oficina, on_delete=models.CASCADE)
    presente = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.aluno} - {self.oficina}"
