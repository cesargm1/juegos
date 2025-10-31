from clases.juegoBase import JuegoBase 

def MostrarJuegos():
   mensaje = """
    ----------------------
    1: Piedra papel tijera
    -----------------------
    2: Ahorcado
    ----------------------
    3: cara o cruz
    -----------------------
    """
   print(mensaje)
   return mensaje

def mostarMenu():
    mensaje =  """
------------------
 1: elejir un juego
-------------------
 2:  ver el ranking
 -------------------
 3: salir
-------------------
           """    
    print(mensaje)
    return mensaje

def menu():
    exit = False
    while(exit is False):
        mostarMenu()
        option = int(input("Introduce una de las opciones: "))
        
        if(option == 1):
            MostrarJuegos()
            elijeJuego = int(input("Elije un numero asociado a un juego: "))
            juego = JuegoBase(elijeJuego)
            print( f"juego elegido: {juego.nombre}")

        if option == 3:
            exit = True
            print("adios")
            break

menu()
