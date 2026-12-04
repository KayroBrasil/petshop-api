from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import ProdutoViewSet, resumo_produtos

router = DefaultRouter()
router.register("produtos", ProdutoViewSet)

urlpatterns = [
    path("produtos/resumo/", resumo_produtos),
    path("", include(router.urls)),
]