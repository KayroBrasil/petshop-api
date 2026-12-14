from django.contrib import admin
from .models import Fornecedor, ItemVenda, Produto, Venda


@admin.register(Fornecedor)
class FornecedorAdmin(admin.ModelAdmin):
    list_display = ("id", "razao_social", "cnpj", "telefone", "email")
    list_filter = ("razao_social",)
    search_fields = ("razao_social", "cnpj", "email")


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "categoria", "fornecedor", "preco", "estoque", "ativo")
    list_filter = ("categoria", "ativo", "fornecedor")
    search_fields = ("nome",)


@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    list_display = ("id", "cliente_nome", "data_venda", "forma_pagamento", "valor_total", "status")
    list_filter = ("status", "forma_pagamento", "data_venda")
    search_fields = ("cliente_nome",)


@admin.register(ItemVenda)
class ItemVendaAdmin(admin.ModelAdmin):
    list_display = ("id", "venda", "produto", "quantidade", "preco_unitario", "desconto", "subtotal")
    list_filter = ("venda", "produto")
    search_fields = ("produto__nome", "venda__cliente_nome")