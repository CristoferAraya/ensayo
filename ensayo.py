def leer_opcion():
    while True:
        print("========== MENU PRINCIPAL ==========")
        print("1. Unidades por tipo de arreglo")
        print("2. Busqueda de arreglos por rango de precio")
        print("3. Actualizar precio de arreglo")
        print("4. Agregar arreglo")
        print("5. Eliminar arreglo")
        print("6. Salir")
        print("=====================================")

        opcion = int(input("Ingrese una opcion :"))
        if opcion <= 0 or opcion >= 6:
            print("Ingrese una opcion  valida")
        else:
            return opcion

def unidades_tipo(tipo_buscado, diccionario_arreglos, diccionario_bodega):
    tipo_buscado = tipo_buscado.strip() .lower() #Ramo -> ramo
    cantidad_arreglos = 0

    for codigo_arreglo, arreglo in diccionario_arreglos.items():
        if tipo_buscado == arreglo[1]:

            for codigo_arreglo_bodega, bodega in diccionario_bodega.items():
                if codigo_arreglo == codigo_arreglo_bodega:
                    cantidad_arreglos +-bodega[1]
                    break

def busqueda_precio(p_min, p_max, diccionario_arreglos, diccionario_bodega):
    lista_arreglos_rango = []
    for codigo_bodega, arreglo_bodega in diccionario_bodega.items():
        precio = arreglo_bodega[0]
        if precio >= p_min and precio <= p_max and arreglo_bodega[1] > 0:
            for codigo_arreglo, arreglo in diccionario_arreglos.items():
                if codigo_arreglo == codigo_bodega:
                    lista_arreglos_rango.append(f"{arreglo[0]} -- {codigo_arreglo}")
                    break
    if len(lista_arreglos_rango) > 0:
        lista_arreglos_rango.sort()
        for arreglo in lista_arreglos_rango:
            print(arreglo)
    else:
        print("No hay arreglo en ese rango de precio")






arreglos = {
    'FLO1': ['Ramo Primavera', 'ramo', 'rosado', 'M', True, 'primavera'],
    'FLO2': ['Caja Elegante', 'caja', 'blanco', 'L', True, 'todoaño'],
    'FLO3': ['Ramo Solar', 'ramo', 'amarillo', 'S', False, 'verano'],
    'FLO4': ['Centro Mesa', 'centro', 'rojo', 'M', True, 'todo año'],
    'FLO5': ['Ramo Bosque', 'ramo', 'verde', 'L', False, 'otoño'],
    'FLO6': ['Caja Noche', 'caja', 'morado', 'M', True, 'invierno'],
}

bodega = {
    'FLO1': [15990, 8],
    'FLO2': [29990, 3],
    'FLO3': [9990, 12],
    'FLO4': [24990, 5],
    'FLO5': [19990, 0],
    'FLO6': [22990, 6],
}
