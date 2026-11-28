from django import forms
from .models import Dinossauro


class DinossauroForm(forms.ModelForm):
    class Meta:
        model = Dinossauro
        fields = ['nome', 'periodo', 'tamanho_metros', 'descricao']
        labels = {
            'nome': 'Nome do dinossauro',
            'periodo': 'Período',
            'tamanho_metros': 'Tamanho em metros',
            'descricao': 'Curiosidades / Como identificar',
        }

    def clean_nome(self):
        nome = self.cleaned_data['nome'].strip()
        if len(nome) < 2:
            raise forms.ValidationError('O nome precisa ter pelo menos 2 letras.')
        if Dinossauro.objects.filter(nome__iexact=nome).exists():
            raise forms.ValidationError('Já existe um dinossauro com esse nome no museu!')
        return nome

    def clean_tamanho_metros(self):
        tamanho = self.cleaned_data['tamanho_metros']
        if tamanho is None or tamanho <= 0:
            raise forms.ValidationError('O tamanho em metros precisa ser maior que 0.')
        return tamanho