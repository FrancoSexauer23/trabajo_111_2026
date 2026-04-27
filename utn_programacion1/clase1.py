import math

#math.pow : se utilza para realizar porencias 
#math.sqrt : se utiliza para calcular potencias 

#entrada

lado_menor=float(input("ingrese el lado menor= "))
diagonal_menor=float(input("ingrese la diagonal menor= "))
lado_mayor= float(input("ingrese el lado mayor= "))

#proceso 

cateto_menor = (diagonal_menor / 2)
cateto_mayor_superior = math.sqrt(math.pow(lado_menor, 2) - math.pow(cateto_menor, 2))
cateto_mayor_inf = (lado_menor ** 2 - cateto_menor ** 2) ** 0.5
diagonal_mayor = cateto_mayor_superior + cateto_mayor_inf
###############################################################
perimetro_varillas = diagonal_mayor + cateto_menor + (lado_menor + lado_mayor) * 2
#########################################################################

area_rectangulo_pequeno = (cateto_menor * cateto_mayor_superior) / 2
area_rectangulo_grande = (cateto_menor * cateto_mayor_inf) / 2
#######################################################################
area_total = area_rectangulo_pequeno + area_rectangulo_grande
################################################

cola_cometa_cm = area_total **  0,1

#salida
