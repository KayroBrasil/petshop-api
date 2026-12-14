from django.db import models


class Fornecedor(models.Model):
    razao_social = models.CharField(max_length=150)
    cnpj = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=15)
    email = models.EmailField()

    class Meta:
        ordering = ["razao_social"]

    def __str__(self):
        return self.razao_social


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
    fornecedor = models.ForeignKey(
        Fornecedor,
        on_delete=models.PROTECT,
        related_name="produtos",
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return self.nome


class Venda(models.Model):
    FORMAS_PAGAMENTO = [
        ("dinheiro", "Dinheiro"),
        ("cartao", "Cartão"),
        ("pix", "Pix"),
    ]

    STATUS_CHOICES = [
        ("aberta", "Aberta"),
        ("paga", "Paga"),
        ("cancelada", "Cancelada"),
    ]

    data_venda = models.DateTimeField(auto_now_add=True)
    cliente_nome = models.CharField(max_length=120)
    forma_pagamento = models.CharField(max_length=20, choices=FORMAS_PAGAMENTO)
    valor_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="aberta")
    produtos = models.ManyToManyField(
        Produto,
        through="ItemVenda",
        related_name="vendas",
    )

    class Meta:
        ordering = ["-data_venda"]

    def __str__(self):
        return f"Venda #{self.id} - {self.cliente_nome}"


class ItemVenda(models.Model):
    venda = models.ForeignKey(
        Venda,
        on_delete=models.CASCADE,
        related_name="itens",
    )
    produto = models.ForeignKey(
        Produto,
        on_delete=models.PROTECT,
        related_name="itens_venda",
    )
    quantidade = models.PositiveIntegerField()
    preco_unitario = models.DecimalField(max_digits=8, decimal_places=2)
    desconto = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"Venda #{self.venda_id} - {self.produto.nome} ({self.quantidade}x)"