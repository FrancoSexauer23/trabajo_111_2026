#9. Los argentinos nativos y por opción desde los dieciséis (16) años y los argentinos
#naturalizados desde los dieciocho (18) años están habilitados a votar. A partir del
#ingreso de la edad del usuario y el estado (si es naturalizado o nativo), se deberá informar si es o no
#posible que la persona concurra a votar en base a la información
#suministrada.

#Estado = str(input("ingreses si es (Nativo / Naturalizado): "))
#edad = int(input("ingrese su edad: "))
#if Estado == "Nativo" and edad > 16 or Estado == "Naturalizado" and edad > 18:
#  print("Podes votar")  
#else:
#     print("no podes votar")


#10. Ingresar el sueldo, estado civil (casado o soltero) y cantidad de hijos 
#de un empleado. Determinar si el empleado debe o no pagar el impuesto a las 
#ganancias. El mismo no se pagará si el empleado es casado con hijos y sus ingresos 
#son menores a $2200000.

#Estado_civil = str(input("Ingrese su estado civil (Casado / Soltero): "))
#Hijos = str(input("¿Usted Tiene Hijos? (Si / NO): "))
#Salario = int(input("Ignrese su salario percibido "))
#
#if Estado_civil == "Casado" and Hijos == "Si" and Salario >= 2200000:
#    print("usted no devera pagra impuesto a las ganacias ")
#else:
#    print("Ustede debe pagar Impuesto a las Ganacias ")


#11. Mostrar un número aleatorio entre el 1 y el 10 inclusive.
#import random
#numero = random.randint(1,10)
#print(numero)

#12. Calcular una nota aleatoria entre el 1 y el 10 inclusive, para luego mostrar un mensaje según el valor:
#
#● 6, 7, 8, 9 y 10 ---> Promoción directa, la nota es ...
#
#● 4 y 5 ---> Aprobado, la nota es ...
#
#● 1, 2 y 3 ---> Desaprobado, la nota es ...


#import random
#numero = random.randint(1,10)
#
#if numero >= 6:
#    print("Promocion directa, la nota es",numero)
#elif numero >= 4:
#    print("Aprobado, la nota es",numero)
#else:
#    print("Desaprobado, la nota es",numero)

# 1Mostrar 10 repeticiones de números ascendentes desde el 1 al 10. 

#cont = 1
#
#while cont <= 9:
#    cont +=1
#    print(cont)

#2 _ Mostrar 10 repeticiones de números descendentes desde el 10 al 1. 

#cont = 11
#
#while cont > 1:
#    cont -=1
#    print(cont)

#3_ Mostrar la suma de los números desde el 1 hasta el 10. 

#cont = 1
#suma = 0#
#while cont < 11:
#    suma += cont
#    cont += 1
#    print(suma)
#
#4_Mostrar la suma de los números pares desde el 1 hasta el 10. 

#cont = 1
#suma = 0
#
#while cont < 10:
#    if cont % 2 == 0:
#        suma += cont
#    cont += 1
#print(suma)

#5 _ Solicitar el ingreso de 5 números, calcular la suma de los números ingresados
#  y el promedio. Mostrar la suma y el promedio por pantalla. 
#c = 1
#suma = 0 
#while c < 5:
#    numero = int(input(f"ingrese un numero{c}: "))
#    suma += numero
#    c += 1
#
#promedio = suma / 5
#print(promedio)
#print(suma)

#6_Solicitar al usuario que ingrese números (hasta que no quiera ingresar más). 
# Calcular la suma de los números ingresados y el promedio de estos. 

#seguri = "s"
#c = 1
#suma = 0
#while seguri == "s":
#    numero = int(input(f"ingrese un numero{c}: "))
#    suma += numero
#    c += 1
#    seguri = (input("desea seguri ingresando datos? (s/n)"))
#
#promedio = suma / 5
#print(promedio)
#print(suma)
#
#7_Solicitar al usuario que ingrese números (hasta que no quiera ingresar más). 
# Calcular la suma de los números positivos y el producto de los negativos. 

seguir = "s"
suma_positva = 0
producto_negativo = 1
cont = 1
suma = 0 
while seguir == "s":
    numero = int(input(f"Ingrese un numero {cont}: "))
    if numero > 0:
        suma_positva += numero
    if numero < 0:
        producto_negativo += numero
    cont += 1
    seguir = (input("desea seguri agregegando datos (s/n)"))

print(producto_negativo)
print(suma_positva)
