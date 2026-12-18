from django.db import transaction
from django.http import HttpResponseRedirect
from .forms import IntegranteFormSet  


class ProjetoIntegranteFormsetMixin:
    formset_class = IntegranteFormSet

    def get_formset(self):     
        if self.request.method in ('POST'):
            return IntegranteFormSet(
                self.request.POST,
                self.request.FILES,
                instance = self.object 
            )

        return IntegranteFormSet(instance=self.object)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['formset'] = self.get_formset()
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context['formset']

        if formset.is_valid():
            with transaction.atomic():
                self.object = form.save()
                formset.instance = self.object
                formset.save()

            return HttpResponseRedirect(self.get_success_url())
        else:
            return self.form_invalid(form)