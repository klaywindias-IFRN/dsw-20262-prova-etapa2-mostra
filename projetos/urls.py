from django.urls import path

from . import views

app_name = "projetos"

urlpatterns = [
    path("", views.ProjetoListView.as_view(), name="index"),
    path("<int:pk>/", views.ProjetoDetailView.as_view(), name="detalhe"),
    
    
]

