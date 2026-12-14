from django.db import models


class Fornecedor(models.Model):
    nome = models.CharField(max_length=120)
    cnpj = models.CharField(max_length=18, unique=True)
    email = models.EmailField(max_length=150, unique=True)
    telefone = models.CharField(max_length=20)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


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
        ("pix", "Pix"),
        ("cartao", "Cartão"),
        ("dinheiro", "Dinheiro"),
    ]

    codigo = models.CharField(max_length=20, unique=True)
    cliente_nome = models.CharField(max_length=120)
    data_venda = models.DateField()
    forma_pagamento = models.CharField(max_length=20, choices=FORMAS_PAGAMENTO)
    valor_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    criado_em = models.DateTimeField(auto_now_add=True)
    produtos = models.ManyToManyField(
        Produto,
        through="ItemVenda",
        related_name="vendas",
    )

    class Meta:
        ordering = ["-data_venda", "-id"]

    def __str__(self):
        return f"Venda {self.codigo} - {self.cliente_nome}"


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
    quantidade = models.IntegerField()
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    desconto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    observacao = models.CharField(max_length=200, blank=True, default="")

    class Meta:
        ordering = ["id"]
        constraints = [
            models.UniqueConstraint(
                fields=["venda", "produto"],
                name="unique_produto_por_venda",
            )
        ]

    def __str__(self):
        return f"{self.venda.codigo} - {self.produto.nome} ({self.quantidade}x)"