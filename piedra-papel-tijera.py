#a continuación realizaremos un juego donde podran participar dos personas

nombre1= input("Ingresar el nombre del jugador 1:  ")
nombre2= input("Ingresar el nombre del jugador 2:  ")

jugador1=input("Hola Jugador1, ¿Qué eligirá: piedra, papel o tijera? ").lower()
jugador2=input("Hola Jugador2, ¿Qué eligirá: piedra, papel o tijera? ").lower()


condition1=jugador1=="piedra" and jugador2=="tijera"
condition2=jugador1=="papel" and jugador2=="piedra"
condition3=jugador1=="tijera" and jugador2=="papel"


if jugador1==jugador2:
    print("¡Ha sido un empate!")
if condition1 or condition2 or condition3:
    print('Ha ganado:', nombre1)   
else:
    print('Ha ganado: ', nombre2)

