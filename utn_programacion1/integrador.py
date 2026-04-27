"""
Integrador while y validaciones.

Los datos requeridos son:

· Apellido
· Edad, entre 18 y 90 años inclusive.
· Estado civil: “Soltero”,”Casado”, “Divorciado” o “Viudo”.
· Número de legajo: valor numérico de 4 cifras, sin ceros a la izquierda.

Una vez ingresados y validados los datos, mostrarlos por pantalla.


A partir de los datos del integrador de validaciones, ingresar datos hasta que el usuario lo desee y calcular:
a. Cantidad de personas cuya edad esta entre 25 y 40.
b. Porcentaje de personas de cada estado civil.
c. Promedio de edades de los casados.
d. Datos de la persona más joven.
e. Datos de la persona viuda con mayor edad.

"""
#Declaraciones e inicializacion de variables 
seguir = "si"
contador_A = 0  

contador_soltero = 0
contador_casado = 0 
acumulador_edades_casados = 0
contador_viudo = 0
contador_divorciados = 0

contador_personas = 0

bandera_primero_persona = false
#minima_edad = 0

while seguir == "si": 
    apellido = input("Ingrese el apellido: ")
    #while seguir != "si": #arreglar
       # seguir =  input("Es correcto su apellido?")     

    edad = int(input ("Ingrese su edad: "))
    while edad < 18 or edad > 90:
        edad = input("¡error!--- Ingrese su edad: ")
     

    estado_civil = input("Ingrese su estado civil. LAS OPCIONES SON: \n Soltero \nCasado\nDivorciado\nViudo")
    while estado_civil != "Soltero" and  estado_civil != "Casado" and estado_civil != "Divorciado" and estado_civil != "Viudo": 
        estado_civil = input("¡error!--- Ingrese su estado civil")

    numero_de_legajo = input("ingrese numero de legajo: ")
    while numero_de_legajo < 1000 or numero_de_legajo > 9999:
        numero_de_legajo = input("reingrese su numero de legajo: ")

    #procesos que se repiten    

    #a. Cantidad de personas cuya edad esta entre 25 y 40.
    if edad >= 25 and edad <= 40:
        contador_A += 1
    

    #b. Porcentaje de personas de cada estado civil.
    match estado_civil:
        case "Divorciado":
            contador_divorciados += 1
        case "Casado":
            contador_casado += 1
        case "Soltero":
            contador_soltero += 1
        case "Viudo":
            contador_viudo += 1
            if contador_viudo == 1 or edad > maxima_edad:
                maxima_edad = edad 
                maxima_apellido = apellido
                maxima_legajo = numero_de_legajo
    #contador_personas  = blablabla (ESTA MANERA ES MENOS EFICIENTE)

    #d. Datos de la persona más joven.    
    if bandera_primero_persona == True or edad < minimo_edad:
        minimo_edad = edad

#"final"
    seguir = input ("Ingresa otra persona? (si/no): ")
    while seguir != "si" and  seguir != "no": 
        seguir = input("¡error!--- Ingresa otra persona? (si/no) ")


#b. Porcentaje de personas de cada estado civil.
contador_personas = contador_divorciados + contador_casado + contador_soltero + contador_viudo

porcentaje_divorciados  = (contador_casado * 100) / contador_personas
porcentaje_casados = (contador_casado * 100) / contador_personas