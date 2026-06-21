from django.contrib import admin
from .models import Categoria, Proveedor, Producto

# ERROR CORREGIDO: admin.py estaba vacío (solo comentario default).
# Se registraron los 3 modelos para que aparezcan en el panel admin.
admin.site.register(Categoria)
admin.site.register(Proveedor)
admin.site.register(Producto)
