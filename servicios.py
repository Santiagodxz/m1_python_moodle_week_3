def agregar_producto(inventario,nombre,precio,cantidad):
    """Agrega un nuevo producto(diccionario) a Inventario(lista)""" 
    
    producto = {
        'nombre': nombre,
        'precio': precio,
        'cantidad': cantidad,
    }

    inventario.append(producto)

def mostrar_inventario(inventario):
    """Muestra los productos(diccionario) que hay registrados en Inventario(lista)
        Si Inventario(lista) está vacío, imprime un aviso de notificación.  
    """
    print(inventario)

def buscar_producto(inventario,nombre):
    """Busca un producto y retorna el dict o None"""

    for item in inventario:
        if nombre == item['nombre']:
            print(f"El producto se encuentra registrado")
            print(f"Producto: {item['nombre']} | Precio: {item['precio']} | Cantidad: {item['cantidad']}")

def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
    """Actializa un producto(diccionario) dentro de Inventario(lista)"""
    for item in inventario:
        if nombre == item['nombre']:
            item.update({'precio': nuevo_precio, 'cantidad': nueva_cantidad})
            print(f"Producto: {item['nombre']} actualizado con éxito!: ")
            print(f"Precio: {item['precio']} | Cantidad: {item['cantidad']}")


def eliminar_producto(inventario, nombre):
    """Elimina un producto(diccionario) de Inventario(lista)"""
    for item in inventario:
        if nombre == item['nombre']:
            print(f"Producto: {item['nombre']} eliminado con exito")
            inventario.remove(item)

def calcular_estadisticas(inventario):
    '''Retorna tupla/dict con métricas
        unidades_totales = suma de cantidad
        - valor_total = suma de precio * cantidad
        - producto_mas_caro (nombre y precio)
        - producto_mayor_stock (nombre y cantidad)
        
        -Opcional) Usa una lambda para calcular el subtotal de cada producto:
        subtotal = (lambda p: p["precio"] * p["cantidad"])
    '''
    unidades_totales = 0
    valor_total = 0
    producto_mas_caro = 0
    producto_mayor_stock = 0
    nombre_producto_mas_caro = ""
    nombre_producto_mayor_stock = ""

    for item in inventario:
        unidades_totales += item['cantidad']
        subtotal = item['precio'] * item['cantidad']
        valor_total += subtotal
        if item['precio'] > producto_mas_caro:
            producto_mas_caro = item['precio']
            nombre_producto_mas_caro = item['nombre']

        if item['cantidad'] > producto_mayor_stock:
            producto_mayor_stock = item['cantidad']
            nombre_producto_mayor_stock = item['nombre']

    print(unidades_totales)
    print(valor_total)
    print(nombre_producto_mas_caro)
    print(producto_mas_caro)
    print(nombre_producto_mayor_stock)
    print(producto_mayor_stock)    

