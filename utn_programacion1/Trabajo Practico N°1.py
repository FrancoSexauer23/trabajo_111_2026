import math

# ______ Datos de entrada __________________________________________
nombre  = input("Ingrese su nombre: ")
color = input("Ingrese su color favorito de prenda: ")
edad = int(input("Ingrese su edad: "))
altura_cm   = float(input("Ingrese su altura en centímetros: "))
contorno_manga_cm = float(input("Ingrese el largo de brazo en centímetros: "))
contorno_ancho_cm   = float(input("Ingrese su contorno de ancho en centímetros: "))
contorno_largo_cm = float(input("Ingrese el largo de torso en centímetros: "))
contorno_hombros_cm = float(input("Ingrese su ancho de hombros en centímetros: "))
genero  = input("Ingrese su género (masculino / femenino / unisex): ").lower()
tipo_prenda = input("Ingrese tipo de prenda (camiseta / remera / buzo): ").lower()
estilo_de_ropa = input("Ingrese su estilo de ropa (deportivo / casual / formal / camisa): ").lower()

# __ Calculos previos__________________________________________________
talle_promedio = (contorno_ancho_cm + contorno_hombros_cm) / 2
relacion_brazo_torso = contorno_manga_cm / contorno_largo_cm
es_talle_grande = talle_promedio > 100

# Rango de edad _________________________
if edad < 10:
    rango_etario = "Niño"
elif edad < 13:
    rango_etario = "Pre-adolescente"
elif edad <= 17:
    rango_etario = "Adolescente"
else:
    rango_etario = "Adulto"

# 12 Reglas de recomendacion ______________________________

if rango_etario == "Adolescente" and tipo_prenda == "buzo" and estilo_de_ropa != "formal":
    recomendacion = "Buzo Hoodie Oversize con estampa urbana"
    justificacion = "Ideal para el estilo relajado y no formal típico de tu franja etaria."

elif rango_etario == "Adulto" and estilo_de_ropa == "formal" and tipo_prenda == "camiseta":
    recomendacion = "Camiseta de vestir de algodón pima, corte recto"
    justificacion = "El corte recto y la tela premium se adaptan a ambientes formales."

elif genero == "femenino" and estilo_de_ropa == "casual" and tipo_prenda == "remera" and not es_talle_grande:
    recomendacion = "Remera crop fit con detalle en cuello"
    justificacion = "El corte crop realza la silueta en talles estándar con un look casual y moderno."

elif genero == "masculino" and estilo_de_ropa == "deportivo" and tipo_prenda == "camiseta":
    recomendacion = "Camiseta deportiva dry-fit con tecnología transpirable"
    justificacion = "Diseñada para el rendimiento físico y la comodidad en movimiento."

elif es_talle_grande and tipo_prenda == "buzo" and estilo_de_ropa == "casual":
    recomendacion = "Buzo amplio de felpa con capucha reforzada, talle especial"
    justificacion = "El corte amplio garantiza comodidad y libertad de movimiento en talles grandes."

elif relacion_brazo_torso > 1.3 and tipo_prenda == "remera":
    recomendacion = "Remera de manga larga con puño elastizado"
    justificacion = "Tu proporción brazo/torso indica brazos largos; las mangas ajustables evitan que suban."


elif rango_etario == "Niño" and estilo_de_ropa == "deportivo":
    recomendacion = "Conjunto deportivo infantil con tela flexible"
    justificacion = "Las prendas infantiles deportivas priorizan libertad de movimiento y durabilidad."

elif rango_etario == "Pre-adolescente" and estilo_de_ropa == "casual" and genero == "unisex":
    recomendacion = "Remera unisex de algodón con print geométrico"
    justificacion = "El diseño neutro y cómodo es perfecto para la etapa de pre-adolescencia."

elif rango_etario == "Adulto" and es_talle_grande and estilo_de_ropa == "formal":
    recomendacion = "Camisa de vestir structured fit en talle especial"
    justificacion = "El corte structured compensa proporciones amplias manteniendo la elegancia formal."


elif relacion_brazo_torso < 0.85 and tipo_prenda == "buzo":
    recomendacion = "Buzo con manga 3/4 o manga ranglán"
    justificacion = "La manga ranglán visualmente alarga el brazo cuando la proporción brazo/torso es corta."


elif genero == "femenino" and estilo_de_ropa == "formal" and tipo_prenda == "buzo":
    recomendacion = "Buzo blazer de punto fino, color neutro"
    justificacion = "Combina la comodidad del buzo con la sobriedad formal requerida."

else:
    recomendacion = "Prenda estándar según tus medidas y preferencias"
    justificacion = "Tu combinación de características es versátil; optamos por una prenda equilibrada."

# Salidas por consola______________________________

print(f"Cliente : {nombre}")
print(f"Edad : {edad} años == {rango_etario}")
print(f"Altura : {altura_cm} cm")
print(f"Género : {genero.capitalize()}")
print(f"Tipo de prenda : {tipo_prenda.capitalize()}")
print(f"Estilo : {estilo_de_ropa.capitalize()}")