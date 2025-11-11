from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('menu/', views.menu, name='menu'),
    path('carrito/', views.carrito, name='carrito'),
    path('nosotros/', views.nosotros, name='nosotros'),
    path('contacto/', views.contacto, name='contacto'),
]
