from django.db import models

class Produto(models.Model):
    CATEGORIAS = [
        ("racao", "Ração"),
        ("brinquedo", "Brinquedo"),
        ("higiene", "Higiene"),
        ("acessorio", "Acessório"),
    ]

    nome = models.CharField(max_length=100)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    estoque = models.IntegerField(default=0)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return self.nome
