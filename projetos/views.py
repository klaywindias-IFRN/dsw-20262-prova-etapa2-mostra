from django.shortcuts import get_object_or_404, render

from .models import Projeto
from django.views.generic import DetailView


class ProjetoDetailView(DetailView):
    model = Projeto
    template_name = 'projetos/projeto_detail.html'
    context_object_name = 'projeto'
    

class ProjetoListView(DetailView):
    model = Projeto
    template_name = 'projetos/index.html'
    context_object_name = 'projetos'   
    
    
class ProjetoDetailView(DetailView):   
    model = Projeto
    template_name = 'projetos/projeto_detail.html'
    context_object_name = 'projeto'

class ProjetoListView(DetailView):
    model = Projeto
    template_name = 'projetos/index.html'
    context_object_name = 'projetos'    
    
class ProjetoDeleteView(DetailView):
    model = Projeto
    template_name = 'projetos/projeto_confirm_delete.html'
    context_object_name = 'projeto'
    
