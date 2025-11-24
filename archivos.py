import csv

def guardar_csv(inventario, ruta, incluir_header=True):
    """
    Reglas:
        Formato de archivo: CSV con separador coma y encabezado: nombre,precio,cantidad
    Validar que el inventario no esté vacío antes de guardar (mensaje claro si lo está).
    Manejar errores con try/except:
        Problemas de permisos/escritura → informar sin cerrar el programa.
    Imprimir mensaje “Inventario guardado en: {ruta}” si todo va bien.
    """
ruta = 'inventario.csv'

with open(ruta, 'a', newline='') as archivo:
    data = csv.writer(archivo, delimiter=',')
    data.writerows()






def cargar_csv(ruta):
    """ 
    Retorna lista de productos con la misma estructura de inventario.
    
    Reglas de validación:
        -El archivo debe tener encabezado válido: nombre,precio,cantidad.
        -Cada fila debe tener exactamente 3 columnas.
        -precio debe convertirse a float y cantidad a int, no negativos.
        -Si hay filas inválidas, omítelas y acumula un contador de errores para informar al final (p. ej. “3 filas inválidas omitidas”).
        -Manejar FileNotFoundError, UnicodeDecodeError, ValueError y errores genéricos con mensajes claros.
    Al cargar, preguntar al usuario:
        “¿Sobrescribir inventario actual? (S/N)”
            Si S: reemplaza inventario por lo cargado.
            Si N: fusiona por nombre:
                Si un nombre ya existe, actualiza precio/cantidad u omite (define una política y muéstrala al usuario; por defecto, actualiza cantidad sumando y si el precio difiere, actualiza al nuevo).
    Al finalizar, refresca la salida/menú y muestra un resumen: productos cargados, filas inválidas, acción (reemplazo/fusión).
    """
    header = "nombre, precio, cantidad"
    
    with open(ruta, "r") as inventario:
        leer = csv.reader(inventario)

        producto = {
            'nombre': "nombre",
            'precio': "precio",
            'cantidad': "cantidad"
        }
        