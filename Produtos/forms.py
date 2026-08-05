from django import forms
from .models import Produto

class ProdutoForm(forms.ModelForm):

    class Meta:
        model = Produto
        fields = ['name', 'description', 'price', 'category','inventory']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'price': forms.FloatField(attrs={'class': 'form-control'}),
            'category': forms.TextInput(attrs={'class': 'form-control'}),
            'inventory': forms.IntegerField(attrs={'class': 'form-control'}),
        }
        labels = {
            'name': 'nome',
            'description': 'descrição',
            'price': 'preço',
            'category': 'categoria',
            'inventory': 'estoque',
        }