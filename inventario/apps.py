from django.apps import AppConfig


class InventarioConfig(AppConfig):
    # ERROR CORREGIDO: Faltaba default_auto_field.
    # Django emitía warnings (models.W042) por no definir explícitamente
    # el tipo de primary key. Se agregó BigAutoField.
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'inventario'
