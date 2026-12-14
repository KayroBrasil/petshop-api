from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (
    FornecedorViewSet,
    ItemVendaViewSet,
    ProdutoViewSet,
    VendaViewSet,
    resumo_produtos,
)

router = DefaultRouter()
router.register("produtos", ProdutoViewSet)
router.register("fornecedores", FornecedorViewSet)
router.register("vendas", VendaViewSet)
router.register("itens-venda", ItemVendaViewSet)

urlpatterns = [
    path("produtos/resumo/", resumo_produtos),
    path("", include(router.urls)),
]