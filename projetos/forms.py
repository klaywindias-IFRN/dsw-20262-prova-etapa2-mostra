from django import forms
from django.forms import ModelForm, inlineformset_factory
from .models import Integrante, Projeto
from django.core.exceptions import ValidationError

class ProjetoModelForm(ModelForm):
    class Meta:
        model = Projeto
        fields = ['titulo', 'resumo', 'area', 'orientador', 'coorientador', 'banner']

        def clean_titulo(self):
            titulo = self.cleaned_data["titulo"]
            if titulo == titulo.upper():
                raise ValidationError("Mensagem do Sistema: O título não pode ser escrito todo em letras maiusculas.")

IntegranteFormSet = inlineformset_factory(
    Projeto,
    Integrante,
    fields = ['nome', 'matricula'],
    extra=2,
    min_num=1
)