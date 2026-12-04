from django.shortcuts import render
from rest_framework import status, viewsets
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from .models import Produto
from .serializers import ProdutoSerializer

class ProdutoViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer

    def get_queryset(self):
        queryset = Produto.objects.all()
        categoria = self.request.query_params.get("categoria")
        ativo = self.request.query_params.get("ativo")

        if categoria:
            queryset = queryset.filter(categoria=categoria)

        if ativo is not None:
            if ativo.lower() == "true":
                queryset = queryset.filter(ativo=True)
            elif ativo.lower() == "false":
                queryset = queryset.filter(ativo=False)

        return queryset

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

@api_view(["GET"])
def resumo_produtos(request):
    total = Produto.objects.count()
    ativos = Produto.objects.filter(ativo=True).count()
    inativos = Produto.objects.filter(ativo=False).count()

    return Response(
        {
            "total_produtos": total,
            "produtos_ativos": ativos,
            "produtos_inativos": inativos,
        },
        status=status.HTTP_200_OK,
    )    
