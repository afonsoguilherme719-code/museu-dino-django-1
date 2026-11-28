from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dino/<int:dino_id>/', views.detalhe, name='detalhe'),
    path('dino/<int:dino_id>/visita/', views.registrar_visita, name='registrar_visita'),
    path('novo/', views.cadastrar, name='cadastrar'),
]