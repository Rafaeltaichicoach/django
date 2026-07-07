from django.urls import path
from . import views

urlpatterns = [
    # LIST
    path('', views.lista_productos, name='lista_productos'),
    # DETAIL
    path('producto/<int:pk>/', views.detalle_producto, name='detalle_producto'),
    # CREATE
    path('producto/nuevo/', views.crear_producto, name='crear_producto'),
    # UPDATE
    path('producto/<int:pk>/editar/', views.editar_producto, name='editar_producto'),
    # DELETE
    path('producto/<int:pk>/eliminar/', views.eliminar_producto, name='eliminar_producto'),
]
