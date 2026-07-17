Prendas={
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False]
}
Bodega={
    'S001': [7990, 12],
    'S002': [19990, 0],
    'S003': [29990, 3],
    'S004': [24990, 6],
    'S005': [17990, 8],
    'S006': [14990, 2]
}
def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")
    print("=====================================")
def selecMenu():
    try:
        x=int(input("Ingrese una opcion entre 1 y 6: "))
        if 0<x<7:
            return x
        else:
            print("Debe seleccionar una ópcion valida")
            input("Presione ENTER para continuar\n")
    except ValueError:
        print("Debe selecionar una opcion valida")
        input("Presione ENTER para continuar\n")
def validacion_codigo(codigo):
    cod=codigo.upper().strip()
    if cod!="":
        return cod not in Prendas and cod not in Bodega
    return False
def validacion_cadenas(string):
    return string.strip()!=""
def validacion_unisex(r):
    resp=r.upper().strip()
    if resp =="S":
        return True
    elif resp=="N":
        return False
    else:
        return "ERROR"
def validacion_precio(valor):
    try:
        precio=int(valor)
        return precio>0
    except:
        return False
def validacion_unidades(cantidad):
    try:
        cant=int(cantidad)
        return 0<=cant
    except:
        return False
def agregar_prenda(codigo,nombre,categoria,talla,color,material,unisex,precio,unidades):
    codigo_upper=codigo.upper().strip()
    if codigo_upper in Prendas or codigo_upper in Bodega:
        return False
    Prendas[codigo_upper]=[nombre,categoria,talla,color,material,bool(unisex)]
    Bodega[codigo_upper]=[int(precio),int(unidades)]
    return True
def unidades_categoria(categoria):
    total=0
    gat=[]
    categoria_limpia=categoria.upper().strip()
    for codigo,prenda in Prendas.items():
        if prenda[1].upper().strip()==categoria_limpia:
            gat.append(1)
            if codigo in Bodega:
                total+=Bodega[codigo][1]
    if len(gat)==0:
        print("Categoria no encontrada")
        return
    print("Total almacenado: ",total)
def busqueda_precio(pmin,pmax):
    impresion=[]
    for codigo,prenda in Bodega.items():
        if pmin<=prenda[0]<=pmax and 0!=prenda[1]:
            impresion.append((Prendas[codigo][0],codigo))
    if len(impresion)!=0:
        impresion.sort(key=lambda item: item[0])
        for p in impresion:
            print(f"{p[0]} -- {p[1]}")
        input("Presione ENTER para continuar")
        return
    print("No hay prendas en ese rango de precios.")
def actualizar_precio(codigo,nuevo_precio):
    if codigo in Bodega:
        Bodega[codigo][0]=nuevo_precio
        return True
    return False
def eliminar_prenda(codigo):
    if codigo in Bodega and codigo in Prendas:
        Bodega.pop(codigo)
        Prendas.pop(codigo)
        return True
    return False
while True:
    menu()
    opcion=selecMenu()
    if opcion==1:
        categoria=input("Ingrese la categoria a buscar: ")
        unidades_categoria(categoria)
    elif opcion==2:
        print("*****Busqueda por precio*****")
        while True:
            try:
                pmin=int(input("Ingrese el precio minimo: $"))
                pmax=int(input("Ingrese el precio maximo: $"))
                if pmax<pmin:
                    print("El precio minimo no puede ser mayor al precio maximo")
                    continue
                elif pmin<0 or pmax<0:
                    print("El precio ingresado no puede ser menor a 0")
                    continue
            except:
                print("Debe ingresar numeros enteros mayores a cero para continuar")
                continue
            else:
                busqueda_precio(pmin,pmax)
                break
    elif opcion==3:
        print("****Actualizacion de precio****")
        while True:
            codigo=input("Ingrese el codigo de la prenda: ").upper()
            try:
                nuevo_precio=int(input("Ingrese el nuevo precio: $"))
                if nuevo_precio<0:
                    print("El precio no puede ser menor a 0")
                    continue
            except:
                print("Debe ingresar un precio válido")
            else:
                if actualizar_precio(codigo,nuevo_precio):
                    print("Precio actualizado")
                else:
                    print("El codigo no existe")
                x=input("¿Desea actualizar otro precio (s/n)?: ").upper()
                if x=="N":
                    print("Volviendo al menu principal")
                    input("Presione ENTER para continuar")
                    break
    elif opcion==4:
        print("****Creacion de prenda****")
        codigo=input("Ingrese codigo: ").upper()
        if not validacion_cadenas(codigo):
            print("El codigo no puede estar vacío")
            continue
        nombre=input("Ingrese nombre de prenda: ")
        if not validacion_cadenas(nombre):
            print("El nombre no puede estar vacío")
            continue
        categoria=input("Ingrese categoria: ")
        if not validacion_cadenas(categoria):
            print("La categoria no puede estar vacía")
            continue
        talla=input("Ingrese talla: ")
        if not validacion_cadenas(talla):
            print("La talla no puede estar vacía")
            continue
        color=input("Ingrese color: ")
        if not validacion_cadenas(color):
            print("El color no puede estar vacío")
            continue
        material=input("Ingrese material: ")
        if not validacion_cadenas(material):
            print("El material no puede estar vacío")
            continue
        unisex=input("¿La prenda es unisex? S/N: ")
        if validacion_unisex(unisex)=="ERROR":
            print("Opcion invalida")
            continue
        else:
            es_unisex=validacion_unisex(unisex)
        precio=input("Ingrese el precio del producto: $")
        if not validacion_precio(precio):
            print("Debe ingresar un numero entero mayor a 0 para continuar")
            continue
        unidades=input("Ingrese la cantidad: ")
        if not validacion_unidades(unidades):
            print("Debe ingresar un numero entero para continuar")
            continue
        if agregar_prenda(codigo,nombre,categoria,talla,color,material,es_unisex,precio,unidades):
            print("Prenda agregada")
        else:
            print("El codigo ya existe")
    elif opcion==5:
        codigo=input("Ingrese el codigo de la prenda a eliminar: ").upper()
        if eliminar_prenda(codigo):
            print("Prenda eliminada")
        else:
            print("El codigo no existe")
    elif opcion==6:
        print("Finalizando programa.")
        break