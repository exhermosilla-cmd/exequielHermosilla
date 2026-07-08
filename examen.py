peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
    
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}
########################################################################################################
#VALIDACIONES

def validarCodigo(codigo):
    if len(codigo.strip())>=4 and codigo not in peliculas and codigo not in cartelera:
        return True
    return False

def validarTitulo(titulo):
    if len(titulo.strip())>=0:
        return True
    return False

def validarGenero(genero):
    if len(genero.strip())>=0:
        return True
    return False

def validarDuracion(duracion):
    try:
        h=int(duracion)
        if h >0:
            return True
        return False
    except:
        return False
    

def validarClasificacion(clasificacion):
    if clasificacion.upper() in ('A', 'B', 'C'):
        return True
    return False

def validarIdioma(idioma):
    if len(idioma.strip())>=0:
        return True
    return False

def es_3d(TD):
    if TD in 's':
        return True
    elif TD in 'n':
        return False

def validarPrecio(precio):
    try:
        p=int(precio)
        if p>0:
            return True
        return False
    except:
        return False

def validarCupos(cupos):
    try:
        c=int(cupos)
        if c>= 0:
            return True
        return False
    except:
        return False


def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    codigo=input("Ingrese codigo:")
    resp=validarCodigo(codigo)
    if resp==False:
        print("Ingrese un codigo valido fuera del cartel")
        return False
    
    titulo=input("Ingrese titulo: ")
    resp=validarTitulo(titulo)
    if resp==False:
        print("Ingrese una pelicula valida")
        return False
    
    genero=input("Ingrese el genero de la pelicula: ")
    resp=validarGenero(genero)
    if resp== False:
        print("Ingrese genero valido")
    
    duracion=input("Ingrese la duracion de la pelicula: ")
    resp=validarDuracion(duracion)
    if resp==False:
        print("Ingrese solo numero entero mayor a 0")
        return False
    
    clasificacion=input("Ingrese la clasificacion (a, b, c): ")
    resp= validarClasificacion(clasificacion)
    if resp==False:
        print("Ingrese la clasificacion correspondiente dentro de a, b, c")
    
    idioma=input("Ingrese idioma: ")
    resp=validarIdioma(idioma)
    if resp==False:
        print("Ingrese un idioma valido")
        return False
    
    es_3d=input("es 3D? s/n: ")
    resp=es_3d(es_3d)
    
    precio=input("Ingrese el precio: ")
    resp= validarPrecio(precio)
    if resp==False:
        print("Ingrese un valor entero mayor a 0")
        return False
    
    cupos=input("Ingrese la cantidad de cupos: ")
    resp= validarCupos(cupos)
    if resp==False:
        print("Ingrese un valor entero igual o mayor a 0")
        return False
    
    agregar=[]
    agregar.append(codigo, titulo, genero, int(duracion), clasificacion, idioma, es_3d, int(precio), int(cupos))
    
    print(agregar)
########################################################################################################
#funciones

def cupos_genero(genero):
    total=0
    for clave, valor in peliculas.items():
        if valor[1].lower() == genero.lower():
            total+= cartelera[clave][1]
    if total==0:
        print("No hay cupos")
    else:
        print(f"hay {total} cupos en {genero}")





##########################################################################################
def busqueda_precio(p_min, p_max):
    lista=[]   
    for clave, valor in cartelera.items():
        if  valor[0] >= p_min  and valor[0] <= p_max and cartelera [clave] [1] > 0:
            titulo=peliculas [clave] [0]
            lista.append(titulo+ "--" + clave)
    if len(lista) == 0:
        print("No hay películas en ese rango de precios.") 
    else:
        lista.sort()
        print(lista)
##########################################################################################


def actualizar_precio(codigo, nuevo_precio):
    if codigo in peliculas:
        cartelera[codigo] [0]=nuevo_precio
        print("valor actualizado")
    else:
        print("el codigo no existe")


def eliminar_pelicula(codigo): 
    if codigo in peliculas:
        del peliculas[codigo]
        del cartelera[codigo]
        print("pelicula eliminada")
    else:
        print("el codigo no existe")



########################################################################################################


def menu():
    print ('''========== MENÚ PRINCIPAL ==========
1. Cupos por género
2. Búsqueda de películas por rango de precio
3. Actualizar precio de película
4. Agregar película
5. Eliminar película
6. Salir
=====================================
''')

def seleccione():
    try:
        op=int(input("Seleccione: "))
        return op
    except:
        0

while True:
    menu()
    op=seleccione()
    match op:
        case 1:
            nombre=input("Ingrese Genero (drama, acción o comedia): ")
            cupos_genero(nombre)
            resp=input("Desea seguir? (s/n)").lower()
            if resp=='n':
                break
        
        #########################################################################
        case 2:
            try:
                pmin=int(input("Ingrese precio minimo: "))
                pmax=int(input("Ingrese precio maximo: "))
                if pmin >0 and pmax >0:
                    busqueda_precio(pmin, pmax)
            except:
                print("Debe ingresar valores enteros")
        ##########################################################################
        
        case 3:
            while True:
                try:
                    clave=input("ingrese codigo de la pelicula")
                    nuevoValor=int(input("Ingrese nuevo valor"))
                    if nuevoValor>0:
                        actualizar_precio(clave,nuevoValor)
                except:
                    print("Ingrese valor entero positivo")
                resp=input("Desea seguir? s/n").lower()
                if resp=="s":
                    continue
                else:
                    break
        
        case 4:
            codigo=input("Ingrese codigo")
            validarCodigo(codigo)
            #Profe semeolvido :,v
        
        case 5:
            while True:
                    clave=input("ingrese codigo de la pelicula")
                    eliminar_pelicula(clave)
                    resp=input("Desea seguir? s/n").lower()
                    if resp=="s":
                        continue
                    else:
                        break
        case 6:
            print("adios..")
            break