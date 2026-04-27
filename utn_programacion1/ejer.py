#numero = int(input("ingresa un numeor: "))
#print(f"Los divisores de {numero} son: ", end="")
#for i in range(1, numero + 1):
#    if numero % i == 0:
#        print(i, end=" ")   
#
#numero = int(input("ingrese un numero: "))
#contador_divisiones = 0
#for i in range(2, numero, 1):
#    print("enstro")
#    if numero % i == 0:
#        contador_divisiones += 1
#
#if numero == 1 or contador_divisiones > 0:
#    print("no es primo")
#else:
#    print("es primo")

#
#for i in range(12):
#    print(f"{i}:")
#    for j in range(12):
#        print(f"\t{j}")
#
numero = int(input("Ingresá un número entero: "))

print(f"Números primos del 1 al {numero}:")

for i in range(2, numero + 1):
    es_primo = True
    for j in range(2, i):
        if i % j == 0:
            es_primo = False
            break
    if es_primo:
        print(i)