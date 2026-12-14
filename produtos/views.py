from django.db.models import Count
from django.db.models.deletion import ProtectedError
from rest_framework import status, viewsets
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from .models import Fornecedor, ItemVenda, Produto, Venda
from .serializers import (
    FornecedorSerializer,
    ItemVendaSerializer,
    ProdutoSerializer,
    VendaSerializer,
)


class FornecedorViewSet(viewsets.ModelViewSet):
    queryset = Fornecedor.objects.all()
    serializer_class = FornecedorSerializer

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {
                    "erro": "Não é possível excluir este fornecedor porque existem produtos vinculados a ele."
                },
                status=status.HTTP_409_CONFLICT,
            )


class ProdutoViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer

    def get_queryset(self):
        queryset = Produto.objects.all()
        categoria = self.request.query_params.get("categoria")
        ativo = self.request.query_params.get("ativo")
        fornecedor = self.request.query_params.get("fornecedor")

        if categoria:
            queryset = queryset.filter(categoria=categoria)

        if ativo is not None:
            if ativo.lower() == "true":
                queryset = queryset.filter(ativo=True)
            elif ativo.lower() == "false":
                queryset = queryset.filter(ativo=False)

        if fornecedor:
            if fornecedor.isdigit():
                queryset = queryset.filter(fornecedor_id=fornecedor)
            else:
                return queryset.none()

        return queryset

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {
                    "erro": "Não é possível excluir este produto porque ele está vinculado a uma venda."
                },
                status=status.HTTP_409_CONFLICT,
            )

    @action(detail=True, methods=["post"])
    def vender(self, request, pk=None):
        produto = self.get_object()
        quantidade = request.data.get("quantidade")

        if quantidade is None:
            return Response(
                {"erro": "Informe o campo quantidade."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            quantidade = int(quantidade)
        except (ValueError, TypeError):
            return Response(
                {"erro": "A quantidade deve ser um número inteiro."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if quantidade <= 0:
            return Response(
                {"erro": "A quantidade deve ser maior que zero."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if quantidade > produto.estoque:
            return Response(
                {"erro": "Estoque insuficiente para esta venda."},
                status=status.HTTP_409_CONFLICT,
            )

        produto.estoque = produto.estoque - quantidade
        produto.save()

        serializer = self.get_serializer(produto)
        return Response(serializer.data, status=status.HTTP_200_OK)


class VendaViewSet(viewsets.ModelViewSet):
    queryset = Venda.objects.all()
    serializer_class = VendaSerializer


class ItemVendaViewSet(viewsets.ModelViewSet):
    queryset = ItemVenda.objects.all()
    serializer_class = ItemVendaSerializer


@api_view(["GET"])
def resumo_produtos(request):
    total = Produto.objects.count()
    ativos = Produto.objects.filter(ativo=True).count()
    inativos = Produto.objects.filter(ativo=False).count()
    por_categoria = list(
        Produto.objects.values("categoria")
        .annotate(total=Count("id"))
        .order_by("categoria")
    )

    return Response(
        {
            "total_produtos": total,
            "produtos_ativos": ativos,
            "produtos_inativos": inativos,
            "por_categoria": por_categoria,
        },
        status=status.HTTP_200_OK,
    )