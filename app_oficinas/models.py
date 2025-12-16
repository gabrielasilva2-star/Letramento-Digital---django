from django.db import models
from app_usuarios.models import Usuario

class Oficina(models.Model):
    titulo = models.CharField(max_length=150)
    descricao = models.TextField()
    data = models.DateField()
    professor = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='oficinas_ministradas'
    )

    def __str__(self):
        return self.titulo
