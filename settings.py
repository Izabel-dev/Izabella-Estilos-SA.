from django import forms
from .models import Produto, Categoria, Pedido

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ["nome", "categoria", "preco", "estoque", "descricao"]

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nome", "descricao"]

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ["produto", "quantidade", "status"]
