from django.shortcuts import render
from .models import Producto

def inicio(request):
    return render(request, 'templateApp/inicio.html')

def menu(request):
    productos_base = [
        {'nombre': 'Empanada de Pino', 'precio': 1800},
        {'nombre': 'Completo Italiano', 'precio': 1500},
        {'nombre': 'Sopaipillas', 'precio': 1000},
        {'nombre': 'Pastel de Choclo', 'precio': 4500},
        {'nombre': 'Cazuela', 'precio': 5000},
    ]

    
    productos_admin = list(Producto.objects.all().values('nombre', 'precio'))
    
    productos = productos_base + productos_admin

    return render(request, 'templateApp/menu.html', {'productos': productos})

def carrito(request):
    return render(request, 'templateApp/carrito.html')

def contacto(request):
    return render(request, 'templateApp/contacto.html')

def nosotros(request):
    return render(request, 'templateApp/nosotros.html')
