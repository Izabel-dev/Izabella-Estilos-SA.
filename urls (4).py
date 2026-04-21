from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views, api_views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'categorias', api_views.CategoriaViewSet)
router.register(r'produtos', api_views.ProdutoViewSet)
router.register(r'pedidos', api_views.PedidoViewSet)

urlpatterns = [
    path('api/', include(router.urls)),

    path('', views.home, name='home'),
    path('cadastro/', views.cadastro_view, name='cadastro'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Produtos
    path('produtos/', views.produto_list, name='produto_list'),
    path('produtos/novo/', views.produto_create, name='produto_create'),
    path('produtos/editar/<int:pk>/', views.produto_update, name='produto_update'),
    path('produtos/deletar/<int:pk>/', views.produto_delete, name='produto_delete'),
    
    # Categorias
    path('categorias/', views.categoria_list, name='categoria_list'),
    path('categorias/novo/', views.categoria_create, name='categoria_create'),
    
    # Pedidos
    path('pedidos/', views.pedido_list, name='pedido_list'),
    path('pedidos/novo/', views.pedido_create, name='pedido_create'),
]
