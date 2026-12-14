from django.contrib import admin
from .models import Fornecedor, ItemVenda, Produto, Venda


@admin.register(Fornecedor)
class FornecedorAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "cnpj", "email", "telefone", "ativo")
    list_filter = ("ativo",)
    search_fields = ("nome", "cnpj", "email")


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "categoria", "fornecedor", "preco", "estoque", "ativo")
    list_filter = ("categoria", "ativo", "fornecedor")
    search_fields = ("nome",)


@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    list_display = ("id", "codigo", "cliente_nome", "data_venda", "forma_pagamento", "valor_total")
    list_filter = ("forma_pagamento", "data_venda")
    search_fields = ("codigo", "cliente_nome")


@admin.register(ItemVenda)
class ItemVendaAdmin(admin.ModelAdmin):
    list_display = ("id", "venda", "produto", "quantidade", "preco_unitario", "desconto")
    list_filter = ("venda", "produto")
    search_fields = ("venda__codigo", "produto__nome")