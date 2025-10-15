from django.shortcuts import render, redirect, get_object_or_404
from .models import Pedido
from decimal import Decimal, InvalidOperation # Importa Decimal y InvalidOperation

# Listar pedidos
def index(request):
    pedidos = Pedido.objects.all().order_by('-fecha_pedido')
    return render(request, 'listar_pedidos.html', {'pedidos': pedidos})

# Ver pedido (opcional, puedes usarlo si quieres detalle)
def ver_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    return render(request, 'ver_pedido.html', {'pedido': pedido})

# Agregar pedido (CORREGIDO)
def agregar_pedido(request):
    if request.method == 'POST':
        usuario = request.POST.get('usuario', 'Anónimo') # Usar .get() con default por seguridad
        estado = request.POST.get('estado', 'Pendiente') # Usar .get() con default
        metodo_pago = request.POST.get('metodo_pago', 'Tarjeta') # Usar .get() con default

        total_str = request.POST.get('total', '0.00') # Obtener la cadena, con default '0.00' si está vacía o no existe

        try:
            # Intentar convertir la cadena a un objeto Decimal
            total_decimal = Decimal(total_str)
        except InvalidOperation:
            # Manejar el error de conversión: asignar un valor seguro y/o mostrar un mensaje al usuario
            print(f"Advertencia: Valor de total inválido recibido: '{total_str}'. Usando 0.00.")
            total_decimal = Decimal('0.00') # Valor por defecto si la entrada es inválida
            # Opcional: podrías añadir un mensaje de error para el usuario aquí
            # messages.error(request, 'El campo Total debe ser un número válido.')
            # return render(request, 'agregar_pedido.html', {'error_message': 'El Total debe ser un número válido.'})
        except Exception as e:
            # Capturar cualquier otra excepción inesperada durante la conversión
            print(f"Error inesperado al procesar total: {e}")
            total_decimal = Decimal('0.00') # Fallback seguro

        try:
            Pedido.objects.create(
                usuario=usuario,
                total=total_decimal, # ¡Usamos el objeto Decimal convertido!
                estado=estado,
                metodo_pago=metodo_pago
            )
            return redirect('inicio')
        except Exception as e:
            print(f"Error al crear el pedido: {e}")
            return render(request, 'agregar_pedido.html', {'error_message': 'No se pudo crear el pedido.'})

    return render(request, 'agregar_pedido.html')

# Editar pedido (CORREGIDO)
def editar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    if request.method == 'POST':
        pedido.usuario = request.POST.get('usuario', pedido.usuario) # Usar .get() con default actual del pedido
        pedido.estado = request.POST.get('estado', pedido.estado)
        pedido.metodo_pago = request.POST.get('metodo_pago', pedido.metodo_pago)

        total_str = request.POST.get('total', str(pedido.total)) # Obtener la cadena, usar el valor actual del pedido si no viene

        try:
            total_decimal = Decimal(total_str)
        except InvalidOperation:
            print(f"Advertencia: Valor de total inválido recibido para edición: '{total_str}'. Manteniendo valor anterior.")
            total_decimal = pedido.total # Mantener el valor original si la nueva entrada es inválida
            # Opcional: podrías añadir un mensaje de error aquí
        except Exception as e:
            print(f"Error inesperado al procesar total en edición: {e}")
            total_decimal = pedido.total # Fallback seguro

        pedido.total = total_decimal # ¡Usamos el objeto Decimal convertido!
        try:
            pedido.save()
            return redirect('inicio')
        except Exception as e:
            print(f"Error al guardar los cambios del pedido: {e}")
            return render(request, 'editar_pedido.html', {'pedido': pedido, 'error_message': 'No se pudieron guardar los cambios.'})

    return render(request, 'editar_pedido.html', {'pedido': pedido})

# Borrar pedido
def borrar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    if request.method == 'POST':
        pedido.delete()
        return redirect('inicio')
    return render(request, 'borrar_pedido.html', {'pedido': pedido})