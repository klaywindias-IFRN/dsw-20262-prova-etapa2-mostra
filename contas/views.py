from django.shortcuts import get_object_or_404, render
from django.views.generic import DetailView

from projetos.models import Projeto

class SignUpView(DetailView):
    template_name = 'contas/signup.html'
    model = Projeto
    
