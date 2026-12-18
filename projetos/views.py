from django.shortcuts import get_object_or_404, render

from django.views.generic import ListView, DetailView, CreateView, UpdateView,DeleteView

from django.contrib.auth.mixins import LoginRequiredMixin

from django.urls import reverse, reverse_lazy

from .models import Projeto

from .forms import ProjetoModelForm, IntegranteFormSet

from .mixins import ProjetoIntegranteFormsetMixin

class ProjetoListView(ListView):
    model = Projeto
    template_name = "projetos/index.html"
    context_object_name = "projetos"


class ProjetoDetailView(DetailView):
    model = Projeto
    template_name = "projetos/projeto_detail.html"
    context_object_name = "projeto"

class ProjetoCreateView(ProjetoIntegranteFormsetMixin, LoginRequiredMixin, CreateView):
    model = Projeto
    form_class = ProjetoModelForm
    template_name = "projetos/projeto_form.html"

    def get_success_url(self):
        return reverse("projetos:detalhe", kwargs={"pk", self.object.pk})

class ProjetoUpdateView(ProjetoIntegranteFormsetMixin, LoginRequiredMixin, UpdateView):
    model = Projeto
    form_class = ProjetoModelForm
    template_name = "projetos/projeto_form.html"

    def get_success_url(self):
        return reverse("projetos:detalhe", kwargs={"pk": self.object.pk})

class ProjetoDeleteView(LoginRequiredMixin, DeleteView):
    model = Projeto
    success_url = reverse_lazy("projetos:index")