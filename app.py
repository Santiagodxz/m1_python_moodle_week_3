import servicios
import archivos

inventario = []

while True:

    print("---MENU PRINCIPAL---")
    print("1. Agregar")
    print("2. Mostrar")
    print("3. Buscar")
    print("4. Actualizar")
    print("5. Eliminar")
    print("6. Estadisticas")
    print("7. Guardar CSV")
    print("8. Cargar CSV")
    print("9. Salir")

    try:
        selection = int(input("Ingrese una opción (1-9): "))
        if selection <0 or selection > 9:
            print("ERROR: Ingresaste un valor incorrecto | Intentalo de nuevo")
        else:
            match selection:
                case 1:
                    
                    nombre = input("Ingrese el nombre del producto: ")
                    precio = float(input("Ingrese el precio del producto: "))
                    if precio < 0:
                        print("ERROR: Ingresaste un número negativo")
                        continue
                    cantidad = int(input("Ingrese la cantidad: "))
                    if cantidad < 0:
                        print("ERROR: Ingresaste un número negativo")
                        continue
                    servicios.agregar_producto(inventario,nombre,precio,cantidad)
                    print(inventario)

                case 2: 

                    servicios.mostrar_inventario(inventario)
                
                case 3:
                    nombre = input("Ingresa el nombre del producto que deseas buscar: ")
                    servicios.buscar_producto(inventario,nombre)
                
                case 4:
                    nombre = input("Ingrese el nombre del producto a actualizar: ")
                    nuevo_precio = float(input("Ingrese el nuevo precio: "))
                    nueva_cantidad = int(input("Ingrese la nueva cantidad: "))

                    servicios.actualizar_producto(inventario,nombre,nuevo_precio,nueva_cantidad)
                
                case 5: 
                    nombre = input("Ingrese el nombre del producto que desea eliminar: ")

                    servicios.eliminar_producto(inventario,nombre)

                case 6: 

                    servicios.calcular_estadisticas(inventario)

                case 7:
                    
                    ruta = "inventario.csv"
                    archivos.guardar_csv(inventario, ruta)

                case 8:

                    ruta = "inventario.csv"
                    resultado = archivos.cargar_csv(ruta)

                    if resultado is None:
                        continue

                    # Si sobrescribió
                    if isinstance(resultado, list):
                        inventario = resultado
                        print("Inventario actualizado.")
                    
                    # Si es fusión
                    elif isinstance(resultado, tuple):
                        accion, nuevos = resultado
                        if accion == "fusion":
                            for prod_nuevo in nuevos:
                                # buscar si existe
                                existe = False
                                for prod_actual in inventario:
                                    if prod_actual["nombre"] == prod_nuevo["nombre"]:
                                        existe = True
                                        # sumar cantidades
                                        prod_actual["cantidad"] += prod_nuevo["cantidad"]
                                        # actualizar precio si cambia
                                        if prod_actual["precio"] != prod_nuevo["precio"]:
                                            prod_actual["precio"] = prod_nuevo["precio"]
                                        break

                                if not existe:
                                    inventario.append(prod_nuevo)

                            print("Inventario fusionado con éxito.")
                case 9:
                    break

    except ValueError:
            print("ERROR: Ingresaste un valor incorrecto | Intentalo de nuevo")