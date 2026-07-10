
def mostrar_menu():
    print("----------Menú Principal-----------")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("-----------------------------------")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese la opcion que desea usar: "))
            if 1 < opcion > 6:
                raise ValueError
            return opcion
        except ValueError:
            print("Ingrese un valor valido entre 1 y 6")

def cupos_tipos(diccionario_plan,diccionario_inscripciones,plan):
    total_cupos = 0
    for key, value in diccionario_plan.items():
        if value[1].lower() == plan:
            total_cupos += diccionario_inscripciones[key][1]
    print(f"El cupo total del plan {plan} es de {total_cupos}")


def busqueda_precio(diccionario_plan,diccionario_inscripciones,precio_minimo,precio_maximo):
    lista_planes_por_precio = []
    for key,value in diccionario_inscripciones.items():
        if precio_minimo < value[1] and value[1] < precio_maximo:
            lista_planes_por_precio.append(f"{diccionario_plan[key][0]}--{key}")
            lista_planes_por_precio.sort()
    print(lista_planes_por_precio)


def buscar_codigo(diccionario_inscripciones,codigo_buscado):
    for codigos in diccionario_inscripciones:
        if codigo_buscado == codigos:
            return True
    return False


def actualizar_precio(diccionario_inscripciones,codigo_buscado,nuevo_precio):
    if buscar_codigo(diccionario_inscripciones,codigo_buscado):
        diccionario_inscripciones[codigo_buscado][1] = nuevo_precio
        return True
    return False
    

def validar_codigo(diccionario_plan,nuevo_codigo):
    if nuevo_codigo.strip() != "" and nuevo_codigo not in diccionario_plan:
        return True
    return False


def validar_texto(texto):
    if texto.strip() != "":
        return True
    return False


def validar_tipo(tipo_plan):
    if tipo_plan == "mensual" or tipo_plan == "trimestral" or tipo_plan == "anual":
        return True
    return False


def validar_numero(numero):
    if numero > 0:
        return True
    return False


def validar_respuesta(respuesta):
    if respuesta == "s":
        return True
    elif respuesta == "n":
        return False


def validar_numero_con_0(numero):
    if numero >= 0:
        return True
    return False
def eliminar_plan(diccionario_plan,diccionario_inscripciones,nuevo_codigo):
    if validar_codigo(diccionario_plan,nuevo_codigo):
        diccionario_plan.pop(nuevo_codigo)
        diccionario_inscripciones(nuevo_codigo)
        return True
    return False
    
    
    



planes = {
    'F001': ['Plan Básico', 'Mensual',1,False,False,'libre'],
    'F002': ['Plan Full', 'Mensual',1,True]
}
inscripciones = {
    'F001': [14990,30],
    'F002': [22990,10]
}
while True:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
        plan = input("Ingrese el tipo de plan del cual desea ver los cupos: ").lower()
        cupos_tipos(planes,inscripciones,plan)
    elif opcion == 2:
        while True:
            try:
                precio_min = int(input("Ingrese el precio mínimo de los planes que desea ver: "))
                precio_max = int(input("Ingrese el precio máximo de los planes que desea ver: "))
                if precio_min < 0 and precio_max >= precio_min:
                    raise ValueError
                else:
                    busqueda_precio(planes,inscripciones,precio_min,precio_max)
                    break
            except ValueError:
                print("Ingrese un valor valido mayor que 0")
            
    elif opcion == 3:
        while True:
            try:
                codigo = input("Ingrese el codigo del plan del cual desea cambiar el precio: ").upper
                nuevo_precio = int(input("Ingrese el nuevo valor del plan"))
                break
            except ValueError:
                print("Ingrese un valor numerico valido")
        if actualizar_precio(inscripciones,codigo,nuevo_precio):
            print("El precio ha sido actualizado")
        else:
            print("El codigo no existe")
        while True:
            pregunta = input("Desea actualizar otro precio? (s/n)").lower()
            
            if pregunta == "s":
                opcion = 3
            elif pregunta == "n":
                break
            else:
                print("Opcion Invalida")
                
    elif opcion == 4:
        lista_planes = []
        lista_inscripciones = []
        
        while True:
            codigo_agregar = input("Ingrese el nuevo codigo a agregar: ").upper
            if validar_codigo(planes,codigo_agregar):
                break
            else:
                print("El codigo ya existe")
                
        while True:
            nombre_plan = input("Ingrese el nombre del plan a agregar: ")
            if validar_texto(nombre_plan):
                lista_planes.append(nombre_plan)
                break
            else:
                print("Ingrese un nombre no vacio")

        while True:
            tipo = input("Ingrese el tipo de plan: ")
            if validar_tipo(tipo):
                lista_planes.append(tipo)
                break
            else:
                print("Tipo de plan invalido")

        while True:
            try:
                duracion = int(input("Ingrese el la duración: "))
                if validar_numero(duracion):
                    lista_planes.append(duracion)
                    break
                else:
                    print("Duracion Invalida")
            except ValueError:
                print("Ingrese un numero valido positivo")
        while True:
            respuesta = input("El plan tiene acceso a piscina?(s/n): ")
            if respuesta != "s" and respuesta != "n":
                print("Opcion Invalida")
            else:
                acceso_piscina = validar_respuesta(respuesta)
                lista_planes.append(acceso_piscina)
                break
            
        while True:
            respuesta_2 = input("El plan incluye calses?(s/n): ")
            if respuesta_2 != "s" and respuesta_2 != "n":
                print("Opcion Invalida")
            else:
                incluye_clases = validar_respuesta(respuesta_2)
                lista_planes.append(incluye_clases)
                break
            
        while True:
            horario = input("Ingrese el horario del plan: ")
            if validar_texto(horario):
                lista_planes.append(horario)
                break
            else:
                print("Horario invalido")
                
        while True:
            try:
                precio = int(input("Ingrese el precio del plan: "))
                if validar_numero(precio):
                    lista_inscripciones.append(precio)
                    
                    break
                else:
                    print("Precio Invalido")
            except ValueError:
                print("Ingrese un valor numerico valido")
                
        while True:
            try:
                cupos = int(input("Ingrese la cantidad de cupos del plan: "))
                if validar_numero_con_0(cupos):
                    lista_inscripciones.append(cupos)
                    break
                else:
                    print("Ingrese una cantidad de cupos valida")
            except ValueError:
                print("Ingrese un numero valido positivo")
                
        planes = {codigo : lista_planes}
        inscripciones = {codigo : lista_inscripciones}
        
    elif opcion == 5:
        while True:
            codigo_eliminar = input("Ingrese el codigo del plan a eliminar: ").upper
            if eliminar_plan(planes,inscripciones,codigo_eliminar):
                print("El codigo se ha eliminado")
            else:
                print("El codigo no se ha eliminado")
                
    elif opcion == 6:
        print("Gracias por usar nuestro sistema :)")
        break

        
