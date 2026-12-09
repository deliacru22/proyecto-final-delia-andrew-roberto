#Juego del ahorcado

#primero importamos los programas externos y clases

import random #para la selección de palabras
import os # para reiniciar el tablero

from Palabra import Palabra
from PalabraFacil import PalabraFacil
from PalabraIntermedio import PalabraIntermedio
from PalabraDificil import PalabraDificil

#listas con los elementos del dibujo del ahorcado y el dibujo vacío

dibujo_ahorcado = ['o','/','/','|','/','\\']
dibujo_vacio=[' ',' ',' ',' ',' ',' ']

#función para dibujar el tablero
def tablero(i,x):
    print('\n')
    print('  '+dibujo_vacio[0]+dibujo_vacio[1])
    print(' '+dibujo_vacio[2]+dibujo_vacio[3])
    print(' '+dibujo_vacio[4]+' '+dibujo_vacio[5])
    print('letras:',i)
    print(x)
    print('\n')

           
#3 matrices para los objetos 'Palabra' separadas por nivel

lista_facil=[
    Palabra('casa','facil',0),
    Palabra('coco','facil',0),
    Palabra('papa','facil',0),
    Palabra('papaya','facil',0),
    Palabra('rata','facil',0)
    ]

lista_intermedio=[
    Palabra('galleta','intermedio',0),
    Palabra('perro','intermedio',0),
    Palabra('aguacate','intermedio',0),
    Palabra('paleta','intermedio',0),
    Palabra('calabaza','intermedio',0)
    ]

lista_dificil=[
    Palabra('platano','dificil',0),
    Palabra('computadora','dificil',0),
    Palabra('libreta','dificil',0)
    ]

#matriz vacía para ingresar los jugadores y una variable para el jugador actual

matriz_usuarios = []
usuario_actual=None


#función para crear un usuario o ingresar a uno existente en la matriz de usuarios

def crear_ingresar_usuario():
    while True:
        nombre = input('Ingresa tu nombre: ').strip()
        if len(nombre.strip())>0:
            break
        else:
            print('El nombre no puede estar vacío')
            
    #algoritmo que busca en matriz_usuarios si el usuario ya existe
    for usuario in matriz_usuarios:
        if usuario[0].lower() == nombre.lower():
            print(f'¡Bienvenido de nuevo {usuario[0]}!')
            return usuario
        
    #si no existe:
    nuevo_usuario = [nombre, 0] #se crea un nuevo usuario
    matriz_usuarios.append(nuevo_usuario) #se agrega a matriz_usuarios
    print(f'¡Usuario {nombre} registrado!')
    return nuevo_usuario
    
#funciones para validar datos que ingrese el usuario
def validar_nivel(x):
    if x=='a' or x=='b' or x=='c':
        return 'valido'
    else:
        print('Dato inválido')

def validar_letra(x,y):
    if len(y.strip())!=1 or not y.isalpha():
        print('Dato inválido. Ingresa solo una letra')
    elif y in x:
        print('Ya usaste esa letra')
    else:
        return 'valido'
    
def validar_continuar(x):
    if x=='s':
        return 'si'
    elif x=='n':
        return 'no'
    else:
        print('Dato inválido. Ingresa solo una letra s o n')
        return -1


#función para calcular la puntuación del jugador en base a los errores en la partida y al nivel de la palabra
def calcular_puntuacion(x,y):
    if y=='a':
        return 6-x
    elif y=='b':
        return 12-(x*2)
    else:
        return 18-(x*3)


#función para elegir una palabra aleatoria de la lista de palabras de acuerdo al nivel elegido por el jugador
def elegir_palabra(x):
    if x=='a':
        return random.choice(lista_facil)
    elif x=='b':
        return random.choice(lista_intermedio)
    else:
        return random.choice(lista_dificil)

#función para buscar la letra ingresada por el usuario dentro de la palabra usando búsqueda lineal
def buscar_letra(x,y,z):
    encontrada = False
    for indice, elemento in enumerate(x):
        if elemento==y:
            z[indice]=y
            encontrada = True
    return encontrada


#función para ordenar las puntuaciones de mayor a menor usando un algoritmo de ordenamiento por inserción
def sortear_puntuaciones(x):
    for elemento in range(1, len(x)):

        auxiliar = x[elemento]
        posicion = elemento

        while posicion > 0 and x[posicion-1][1] < auxiliar[1]:

            x[posicion] = x[posicion-1]
            posicion -= 1

        x[posicion] = auxiliar
    
    return x


#función para mostrar un menú de las puntuaciones globales (matriz_usuarios) sorteadas
def mostrar_puntuaciones():

    sortear_puntuaciones(matriz_usuarios) #llama a la función para ordenar los usuarios por puntuaciones

    #muestra la matriz de usuarios
    print('\nTABLA DE PUNTUACIONES\n')

    print('POSICIÓN   JUGADOR       PUNTOS')

    for i in range(len(matriz_usuarios)):

        print(f'{i+1:<11}{matriz_usuarios[i][0]:<14}{matriz_usuarios[i][1]}')
    
    #da al usuario una opción para salir del menú de puntuaciones mediante un do-while
    while True:
        salir=str(input('\nPresiona 1 para regresar al menú\n'))
        if salir=='1':
            break
        


#función que abre el menú principal y da al jugador diferentes opciones       
def menu(usuario_actual):
    print('\nAntes de jugar, crea un usuario') #primero pide al jugador crear un usuario nuevo
    usuario_actual = crear_ingresar_usuario() #llama a la función para crear usuario y añadirlo a la matriz
    #usa un do-while para que el usuario ingrese opciones
    while True:
        print('\nMENÚ DEL JUEGO\n')
        opcion=str(input('Ingresa una opción:\n   1:Jugar nueva partida\n   2:Ver puntajes\n   3:Crear o ingresar otro usuario\n   4:Salir\n'))
        
        #ciclo match con la opción del usuario
        match opcion:
            case '1':
                partida(usuario_actual) #llama a la función partida con el usuario_actual
            case '2':
                mostrar_puntuaciones() #llama a la función para mostrar el menú de puntuaciones
            case '3':
                usuario_actual=crear_ingresar_usuario() #llama a la función y lo guarda en la variable usuario_actual
            case '4':
                print('¡Gracias por jugar!')
                print('Saliendo...')
                break #sale del programa
            case _:
                print('Opción no válida.')


#función para las partidas usando el usuario actual
def partida(usuario_actual):
    
    print('\nPARTIDA NUEVA\n')
    
    #do-while
    while True:
        
        #resetea el dibujo del ahorcado
        os.system('cls')
        dibujo_vacio[:]=[' ',' ',' ',' ',' ',' ']
        print(f'Jugador actual: {usuario_actual[0]}') #escribe el usuario que está jugando
        
        #do-while para pedir al usuario que ingrese el nivel
        while True :
            nivel=str(input('\ningresa un nivel: a: facil, b: intermedio o c: dificil\n')).lower()
            if validar_nivel(nivel)=='valido': #llama a la función para validar la entrada del usuario
                break
            
        #define variables dentro de la función que se reinician al terminar la partida
        palabra_actual=elegir_palabra(nivel) #llama a la función para seleccionar aleatoriamente la palabra
        letra_usuario=0 #para almacenar la letra que ingrese el usuario
        lista_letras_palabra=[] #para almacenar las letras de la palabra
        palabra_vacia=['_' for _ in Palabra.get_palabra(palabra_actual)] #para mostrar al usuario los espacios y las letras
        Palabra.set_cantidadLetras2(palabra_actual) #llama a la función del objeto Palabra
        letras_usadas=[] #para almacenar las letras ya usadas por el usuario
        errores=0 #contador para los errores del jugador
        max_errores=len(dibujo_ahorcado) #para mantener el máximo de errores
        
        #ciclo for para almacenar cada letra en lista_letras_palabra
        for letra in Palabra.get_palabra(palabra_actual):
            lista_letras_palabra.append(letra)
            
        #ciclo while para que el usuario juegue hasta que el dibujo del ahorcado se complete
        while errores < max_errores and '_' in palabra_vacia:
            tablero(Palabra.get_cantidadLetras2(palabra_actual),palabra_vacia)
            
            #ciclo do-while para que el usuario ingrese letras
            while True:
                print('Letras usadas:',letras_usadas) #muestra al usuario las letras que ya usó
                letra_usuario=str(input('ingresa una letra a adivinar\n')).lower()
                if validar_letra(letras_usadas,letra_usuario)=='valido': #llama a la función para validar la letra del usuario
                    break
            
            letras_usadas.append(letra_usuario) #añade a la lista la letra que ingresó el usuario
            
            #if para mostrar si el usuario acertó la letra o no
            if buscar_letra(Palabra.get_palabra(palabra_actual), letra_usuario, palabra_vacia)==False: #llama a la función para buscar la letra en la palabra
                # si el jugador se equivoca, suma 1 a la variable de errores e intercambia un dibujo vacío por una parte del ahorcado
                errores=errores+1 
                dibujo_vacio[errores-1]=dibujo_ahorcado[errores-1]
                print(f'¡Fallaste! La letra {letra_usuario} no está.')
            else:
                print(f'¡Acertaste! La letra {letra_usuario} sí está.')
         
        tablero(Palabra.get_cantidadLetras2(palabra_actual),palabra_vacia)
        
        #comprueba si el jugador ganó o perdió contando si hay espacios vacíos en la palabra
        if '_' not in palabra_vacia: 
            puntuacion = calcular_puntuacion(errores, nivel) #llama a la función de calcular la puntuación y la almacena en una variable
            print(f'¡Ganaste!. Puntuación: {puntuacion}\n')
        else:
            puntuacion = 0
            print(f'¡Perdiste! Te quedaste sin intentos. La palabra era: {Palabra.get_palabra(palabra_actual)}\n')
        
        #suma la puntuación al respectivo jugador y la muestra al usuario
        usuario_actual[1]=usuario_actual[1]+puntuacion 
        print(f'Puntuación de {usuario_actual[0]}: {usuario_actual[1]}')
        
        #llama a la función para sortear las puntuaciones de los usuarios
        sortear_puntuaciones(matriz_usuarios)
        
        #pregunta al usuario si quiere seguir jugando o regresar al menú principal
        continuar=str(input('¿Desea continuar jugando? S/N\n')).lower()
        
        while validar_continuar(continuar)==-1:
            continuar=str(input('¿Deseas continuar? S/N\n')).lower()
        if validar_continuar(continuar)=='no':
            print('Saliendo de la partida...')
            break
        

#al inicio del programa, imprime una sola vez este mensaje y el dibujo del ahorcado
print('BIENVENIDO AL JUEGO DEL AHORCADO')
print('  '+dibujo_ahorcado[0]+dibujo_ahorcado[1])
print(' '+dibujo_ahorcado[2]+dibujo_ahorcado[3])
print(' '+dibujo_ahorcado[4]+' '+dibujo_ahorcado[5])

#llama a la función para abrir el menú
menu(usuario_actual)