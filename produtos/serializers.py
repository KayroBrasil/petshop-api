from rest_framework import serializers
from .models import Fornecedor, ItemVenda, Produto, Venda


class FornecedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fornecedor
        fields = ["id", "razao_social", "cnpj", "telefone", "email"]
        read_only_fields = ["id"]


class ProdutoSerializer(serializers.ModelSerializer):
    fornecedor = serializers.PrimaryKeyRelatedField(
        queryset=Fornecedor.objects.all(),
        required=False,
        allow_null=True,
        error_messages={
            "does_not_exist": "Fornecedor com ID {pk_value} não encontrado.",
            "incorrect_type": "Informe o ID numérico de um fornecedor válido.",
        },
    )

    class Meta:
        model = Produto
        fields = [
            "id",
            "nome",
            "categoria",
            "preco",
            "estoque",
            "ativo",
            "fornecedor",
            "criado_em",
        ]
        read_only_fields = ["id", "criado_em"]

    def validate_preco(self, value):
        if value <= 0:
            raise serializers.ValidationError("O preço deve ser maior que zero.")
        return value

    def validate_estoque(self, value):
        if value < 0:
            raise serializers.ValidationError("O estoque não pode ser negativo.")
        return value


class VendaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venda
        fields = [
            "id",
            "data_venda",
            "cliente_nome",
            "forma_pagamento",
            "valor_total",
            "status",
        ]
        read_only_fields = ["id", "data_venda"]

    def validate_valor_total(self, value):
        if value < 0:
            raise serializers.ValidationError("O valor total não pode ser negativo.")
        return value


class ItemVendaSerializer(serializers.ModelSerializer):
    venda = serializers.PrimaryKeyRelatedField(
        queryset=Venda.objects.all(),
        error_messages={"does_not_exist": "Venda com ID {pk_value} não encontrada."},
    )
    produto = serializers.PrimaryKeyRelatedField(
        queryset=Produto.objects.all(),
        error_messages={"does_not_exist": "Produto com ID {pk_value} não encontrado."},
    )

    class Meta:
        model = ItemVenda
        fields = [
            "id",
            "venda",
            "produto",
            "quantidade",
            "preco_unitario",
            "desconto",
            "subtotal",
        ]
        read_only_fields = ["id"]

    def validate_quantidade(self, value):
        if value <= 0:
            raise serializers.ValidationError("A quantidade deve ser maior que zero.")
        return value

    def validate_preco_unitario(self, value):
        if value <= 0:
            raise serializers.ValidationError("O preço unitário deve ser maior que zero.")
        return value

    def validate_desconto(self, value):
        if value < 0:
            raise serializers.ValidationError("O desconto não pode ser negativo.")
        return value

    def validate_subtotal(self, value):
        if value < 0:
            raise serializers.ValidationError("O subtotal não pode ser negativo.")
        return value