from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista, name='lista'),
    path('videojuego/<int:id>/', views.detalle, name='detalle'),
]