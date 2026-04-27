edad = int(input("ingrese sun edad: "))
if edad < 10:
    rango_etario = "Niño"
elif edad <= 17:
    rango_etario = "Adolescente"
elif edad < 40:
    rango_etario = "Adulto"
else:
    rango_etario = "Adulto-Mayor"

print(rango_etario)