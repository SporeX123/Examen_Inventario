from django.urls import path
from . import views

urlpatterns = [
    #Inicio
    path('inicio/', views.inicio, name='inicio'),

    # Producto
    path('nuevo/', views.ProductoCreateView.as_view(), name='producto_create'),
    path('editar/<slug:slug>/', views.ProductoUpdateView.as_view(), name='producto_update'),
    path('eliminar/<slug:slug>/', views.ProductoDeleteView.as_view(), name='producto_delete'),

    # Categoría
    path('categorias/', views.CategoriaListView.as_view(), name='categoria_list'),
    path('categorias/nuevo/', views.CategoriaCreateView.as_view(), name='categoria_create'),
    path('categorias/editar/<int:pk>/', views.CategoriaUpdateView.as_view(), name='categoria_update'),
    path('categorias/eliminar/<int:pk>/', views.CategoriaDeleteView.as_view(), name='categoria_delete'),

    # Proveedor
    path('proveedores/', views.ProveedorListView.as_view(), name='proveedor_list'),
    path('proveedores/nuevo/', views.ProveedorCreateView.as_view(), name='proveedor_create'),
    path('proveedores/editar/<int:pk>/', views.ProveedorUpdateView.as_view(), name='proveedor_update'),
    path('proveedores/eliminar/<int:pk>/', views.ProveedorDeleteView.as_view(), name='proveedor_delete'),

    #Splash
    path('', views.splash, name='splash'),
    path('inventario/', views.ProductoListView.as_view(),
        name='producto_list'),
]
