from django.db import models

class Material(models.Model):
    titulo = models.CharField(max_length=150)
    arquivo = models.FileField(upload_to='materiais/')
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo
