from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='inicio'),
    path('pedidos/<int:id>/', views.ver_pedido, name='ver_pedido'),
    path('pedidos/agregar/', views.agregar_pedido, name='agregar_pedido'),
    path('pedidos/editar/<int:id>/', views.editar_pedido, name='editar_pedido'),
    path('pedidos/borrar/<int:id>/', views.borrar_pedido, name='borrar_pedido'),
]