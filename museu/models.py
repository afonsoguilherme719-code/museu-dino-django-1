from django.db import models


class Dinossauro(models.Model):
    PERIODOS = [
        ('triassico', '🌋 Triássico'),
        ('jurassico', '🌿 Jurássico'),
        ('cretaceo', '☄️ Cretáceo'),
    ]

    nome = models.CharField(max_length=50)
    periodo = models.CharField(max_length=20, choices=PERIODOS)
    tamanho_metros = models.FloatField(default=1.0)
    descricao = models.TextField(blank=True)
    visitas = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.nome