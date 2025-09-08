
from django.contrib import admin
from django.urls import path
from candidaturas import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('vagas/', views.vaga_list, name='vaga_list'),
    path("vagas/novo/", views.vaga_create, name="vaga_create"),
    path('candidatos/', views.candidato_list, name='candidato_list'),
    path('candidaturas/', views.candidatura_list, name='candidatura_list'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('', views.home, name='home'),
]
