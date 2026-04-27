#objetivo 
#1. legibilidad 
#2 depuracion 
#3. modificacion
#4. reutilizacion
#5. Inddependecia
#
#anatomia 
#
#Desarrollada
#Invocada
#
#
#Ejemplo 
#
#....

#def pedir_numero(mensaje):
#    numero = float(input(mensaje))
#
#    return numero
#
#def calcular_juvilacion(salario):
#    nuevo_salario = salario - (salario * 10/100)
#
#    return nuevo_salario
#
#
######################################################
#
#salario = pedir_numero("ingrese su salario: ")
#altura = pedir_numero("Ingrese su altura: ")
#
#salario_con_descuento = calcular_juvilacion(salario)
#
#print(f"El salario es: {salario}")
#print(f"Su altura es: {altura}")
#print(f"Sueldo con descuento: {salario_con_descuento}")

#def solicitar_numero(a):
#    a % 2 == 0 
#
#a = int(input("ingrese un numero "))
#
#print(f"el numero es par")
#
#print(f"el numero es impar")
   

#Crea una función que verifique si un número dado es par o impar. 
#La función retorna True si el número es par, False en caso contrario.

def Verificaion_par(numeor):
    if numeor % 2 == 0:
        numero = (True)
    else:
        numero = (False)
    return numero

Verificaion_par(4)

#Define una función que encuentre el máximo de tres números. 
#La función debe aceptar tres argumentos y devolver el número más grande.

def Numero_Maximo(argumento_1, argumento_2, argumento_3):
    Numero_Maximo 


    max_numero = num
min_numero = num
pos_max = 1
pos_min = 1


for cont in range(2, cat_numero+1):
    print("Inserte numeros ",(cont))
    num = int(input())
    if num > max_numero:
        max_numero = num
        pos_max = cont
    if num < min_numero:
        min_numero = num
        pos_min = cont
