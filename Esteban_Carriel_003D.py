planes = {
'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
'F003': ['Plan Estudiante', 'trimestral', 3, False, True,
'tarde'],
'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}

#Nombre plan | tipo de plan m-t-a | 
inscripciones = {
'F001': [14990, 30],
'F002': [22990, 10],
'F003': [39990, 0],
'F004': [35990, 6],
'F005': [159990, 2],
'F006': [18990, 15],
}

def leer_opcion():
    while True:
        try:
            opc = int(input('Ingrese una opción: '))
            if 1 <= opc <= 6:
                return opc
            elif opc < 0:
                print('Error: la opción ingresada no puede ser negativa.')
            else:
                print('Debe seleccionar una opción válida')
                continue
        except ValueError:
            print('Por favor el valor solicitado tiene que ser númerico.')
def tipo_validacion():
    while True:
        tipo = input('\n[Mensual|Trimestral|Anual]\nIngrese tipo de plan: ')
        
        tipo = tipo.lower()

        if tipo in ['mensual','trimestral','anual']:
            return tipo
        print('No existe este tipo de plan.')
def cupos_tipo(tipo):
    total = 0
    for codigo,datos in planes.items():
        if datos[1].lower() == tipo.lower():
            print('=' * 40)
            print(f'[Codigo: {codigo} | Tipo de plan: {datos[0]} | Cupos disponibles: ({inscripciones[codigo][1]}) ]')
            total += inscripciones[codigo][1]
    print('=' * 40)
    print(f'Total de cupos disponibles: {total}')
    print('=' * 40)
def validar(msg:str):
    while True:
        try:
            valor = int(input(msg))
            if valor == 0:
                print('Por favor, el valor ingresado no puede ser igual a 0.')
            elif valor < 0:
                print('Por favor, el valor ingresado no puede ser negativo. ')
            else:
                return valor
        except:
            print('Por favor, Ingresar números enteros.')
def busqueda_precio(p_min,p_max,inscripciones,planes):

    lista = []

    for codigo,datos in inscripciones.items():
        if datos[0] >= p_min and datos[0] <= p_max and datos[1] > 0:
            lista.append(planes[codigo][0]+'-'+codigo)

    if len(lista) == 0:
        print('No hay planes en ese rango de precios')
    else:
        lista.sort()
        print('\n')
        print('=' * 40)
        for i in lista:
            print(f'-> {i}')    
        print('=' * 40)
def validar_texto(msg):
    while True:

        texto = input(msg)
        if texto.strip() != '':
            return texto
        else:
            print('No puede estar vacio')
def buscar_codigo(codigo):
    return codigo.upper() in planes
def actualizar_precio(codigo, nuevo_precio, inscripciones):
    codigo = codigo.upper()
    if buscar_codigo(codigo):
        inscripciones[codigo][0]=nuevo_precio
        return True
    return False
def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, planes, inscripciones):
    codigo = codigo.upper()
    if buscar_codigo(codigo):
        return False

    planes[codigo]=[nombre,tipo,duracion,acceso_piscina,incluye_clases,horario]
    inscripciones[codigo]=[precio,cupos]
    return True
def eliminar_plan(codigo):
    codigo = codigo.upper()
    if buscar_codigo(codigo):
        del planes[codigo]
        del inscripciones[codigo]
        return True
    return False
def validar_string2(msg:str):
    opc = input(msg).lower()
    if opc == 's':
        return True
    elif opc == 'n':
        return False
    print('Por favor intentar colocar de nuevo la opción correspondiente:  [ s / n ] ')
def busqueda_precio(p_min,p_max,inscripciones,planes):

    lista = []

    for codigo,datos in inscripciones.items():
        if datos[0] >= p_min and datos[0] <= p_max and datos[1] > 0:
            lista.append(planes[codigo][0]+'-'+codigo)

    if len(lista)==0:
        print('No hay planes en ese rango de precios')
    else:
        lista.sort()
        print('\n')
        print('=' * 40)
        for i in lista:
            print(f'-> {i}')    
        print('=' * 40)
        
while True:
    print('\033[93m\033[1m')
    print('========== MENÚ PRINCIPAL ==========')
    print('1. Cupos por tipo de plan')
    print('2. Búsqueda de planes por rango de precio')
    print('3. Actualizar precio de plan')
    print('4. Agregar plan')
    print('5. Eliminar plan')
    print('6. Salir del pograma')
    print('=====================================')

    opc = leer_opcion()

    if opc == 1:
        tipo = tipo_validacion()
        cupos_tipo(tipo)
    elif opc == 2:
        while True:
            try:
                p_min = int(input('Ingresa el precio minimo: '))
                p_max = int(input('Ingresa el precio maximo: '))
            except ValueError:
                print('Debe ingresar valores enteros')
                continue
            if p_min >= p_max:
                print('El valor del precio minimo tiene que ser menor y el precio mayor: Respetando el minimo/maximo.')
            else:
                break
        busqueda_precio(p_min, p_max, inscripciones, planes)
    elif opc == 3:
        while True:
            codigo = validar_texto('Ingrese codigo: ')
            codigo = codigo.upper()

            if buscar_codigo(codigo):
                precio = validar('Ingrese nuevo precio: ')
                actualizar_precio(codigo,precio,inscripciones)
                print('Precio actualizado')
            else:
                print('El código no existe')

            seguir = input('¿Desea actualizar otro precio? (s/n): ')
            seguir = seguir.lower()
            if seguir == 'n':
                break
            else:
                continue
    elif opc == 4:
        while True:
            codigo = validar_texto('Ingrese codigo: ')
            codigo = codigo.upper()
            if buscar_codigo(codigo):
                print('El codigo ya existe')
            else:
                break
        #Esto fuera del while.
        nombre = validar_texto('Ingrese tipo (mensual/trimestral/anual)')
        tipo = tipo_validacion()
        if tipo == 'mensual':
            duracion = 1
        elif tipo == 'trimestral':
            duracion = 3
        elif tipo == 'anual':
            duracion = 12
        else:
            print('Intente de nuevo con: [Mensual|Trimestral|Anual]')
            continue
        tipo = tipo.capitalize
        
        acceso_piscina = validar_string2('Incluye piscina? (s/n): ')
        incluye_clases = validar_string2('Incluye clases? (s/n): ')
        horario = validar_texto('Ingrese horario: ')
        precio = validar('Ingrese precio mensual: ')
        cupos = validar('Ingrese cupos: ')

        if agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, planes, inscripciones):
            print('Plan agregado con exito.')
        else:
            print('No se pudo agregar.')
    elif opc == 5:
        codigo = validar_texto('Ingrese codigo: ')
        if buscar_codigo(codigo):
            validar = input('¿Seguro que desea eliminar? (s/n): ').lower()

            if validar == 's':
                eliminar_plan(codigo)
                print('Plan eliminado')
            else:
                print('Operacion cancelada')
        else:
            print('El código no existe')
    elif opc == 6:
        print('Programa finalizado')
        break