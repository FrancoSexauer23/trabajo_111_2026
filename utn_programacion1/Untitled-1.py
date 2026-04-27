import math

# ── CONTADORES GENERALES ──────────────────────────────────────────
seguir = "si"

contador_clientes_total      = 0
contador_niños               = 0
contador_pre_adolescentes    = 0
contador_adolescentes        = 0
contador_adultos             = 0

contador_masculino           = 0
contador_femenino            = 0
contador_otro                = 0

contador_camiseta            = 0
contador_remera              = 0
contador_buzo                = 0

contador_deportivo           = 0
contador_casual              = 0
contador_formal              = 0

# ── ACUMULADORES ─────────────────────────────────────────────────
suma_edades                      = 0
suma_talle_hombre_deportivo_40   = 0   # ← CAMBIO 3: acumulador nuevo
contador_hombre_deportivo_40     = 0   # ← CAMBIO 3: contador nuevo

# ── BANDERAS ─────────────────────────────────────────────────────
bandera_menor              = True
bandera_mayor              = True
bandera_mayor_condicionado = True

# ── CONTADORES DE RECOMENDACIONES ────────────────────────────────
# ← CAMBIO 4: bloque entero nuevo
cont_rec_1  = 0
cont_rec_2  = 0
cont_rec_3  = 0
cont_rec_4  = 0
cont_rec_5  = 0
cont_rec_6  = 0
cont_rec_7  = 0
cont_rec_8  = 0
cont_rec_9  = 0
cont_rec_10 = 0
cont_rec_11 = 0
cont_rec_12 = 0

# ════════════════════════════════════════════════════════════════
while seguir == "si":

    # ── DATOS DE ENTRADA ─────────────────────────────────────────
    nombre             = input("Ingrese el nombre del cliente: ")
    color              = input("Ingrese el color que busca de prenda: ")
    edad               = int(input("Ingrese su edad: "))
    while edad < 1 or edad > 100:
        edad           = int(input("Error, reingrese la edad: "))

    altura_cm          = float(input("Ingrese su altura en centímetros: "))
    contorno_manga_cm  = float(input("Ingrese el largo de brazo en centímetros: "))
    contorno_ancho_cm  = float(input("Ingrese su contorno de ancho en centímetros: "))
    contorno_largo_cm  = float(input("Ingrese el largo de torso en centímetros: "))
    contorno_hombros_cm= float(input("Ingrese su ancho de hombros en centímetros: "))

    genero             = input("Ingrese su género (masculino / femenino / otro): ")
    while genero != "masculino" and genero != "femenino" and genero != "otro":
        genero         = input("ERROR, reingrese su genero: ")

    tipo_prenda        = input("Ingrese tipo de prenda que busca (camiseta / remera / buzo): ")
    while tipo_prenda != "camiseta" and tipo_prenda != "remera" and tipo_prenda != "buzo":
        tipo_prenda    = input("ERROR, reingrese otro tipo de prenda: ")

    estilo_de_ropa     = input("Ingrese su estilo de ropa (deportivo / casual / formal): ")
    while estilo_de_ropa != "deportivo" and estilo_de_ropa != "casual" and estilo_de_ropa != "formal":
        estilo_de_ropa = input("ERROR, ingrese otro estilo de ropa: ")

    # ── CÁLCULOS PREVIOS ─────────────────────────────────────────
    talle_promedio       = (contorno_ancho_cm + contorno_hombros_cm) / 2
    relacion_brazo_torso = contorno_manga_cm / contorno_largo_cm

    if talle_promedio < 90:
        talle_final = "S"
        if contorno_largo_cm > 70:
            print("Aviso: El talle S puede quedarte corto de largo.")
    elif talle_promedio <= 105:
        talle_final = "M"
        if contorno_largo_cm > 75:
            print("Aviso: El talle M puede quedarte corto de largo.")
    elif talle_promedio <= 120:
        talle_final = "L"
    else:
        talle_final = "XL"

    es_talle_grande = talle_final == "XL"   # ← CAMBIO 2: antes era talle_promedio > 100

    # ── RANGO ETARIO ─────────────────────────────────────────────
    if edad < 10:
        rango_etario = "Niño"
        contador_niños += 1
    elif edad < 13:
        rango_etario = "Pre-adolescente"
        contador_pre_adolescentes += 1
    elif edad <= 17:
        rango_etario = "Adolescente"
        contador_adolescentes += 1
    else:
        rango_etario = "Adulto"
        contador_adultos += 1

    contador_clientes_total += 1
    suma_edades += edad

    # ── MÍNIMO GENERAL (edad) ────────────────────────────────────
    if bandera_menor or edad < minimo_edad:
        minimo_nombre      = nombre
        minimo_edad        = edad
        minimo_genero      = genero
        minimo_tipo_prenda = tipo_prenda
        minimo_estilo      = estilo_de_ropa
        bandera_menor      = False

    # ── MÁXIMO GENERAL (edad) ────────────────────────────────────
    if bandera_mayor or edad > maximo_edad:
        maximo_nombre      = nombre
        maximo_edad        = edad
        maximo_genero      = genero
        maximo_tipo_prenda = tipo_prenda
        maximo_estilo      = estilo_de_ropa
        bandera_mayor      = False

    # ── CONTEOS POR GÉNERO ───────────────────────────────────────
    match genero:
        case "masculino":
            contador_masculino += 1
            if tipo_prenda == "remera" and estilo_de_ropa == "casual":
                if bandera_mayor_condicionado or edad > maximo_edad_condicionado:
                    maximo_nombre_condicionado      = nombre
                    maximo_edad_condicionado        = edad
                    maximo_genero_condicionado      = genero
                    maximo_tipo_prenda_condicionado = tipo_prenda
                    maximo_estilo_condicionado      = estilo_de_ropa
                    bandera_mayor_condicionado      = False
        case "femenino":
            contador_femenino += 1   # ← CAMBIO 1: antes era solo "contador_femenino" sin += 1
        case "otro":
            contador_otro += 1

    # ── CONTEOS POR PRENDA ───────────────────────────────────────
    match tipo_prenda:
        case "camiseta":
            contador_camiseta += 1
        case "remera":
            contador_remera += 1
        case "buzo":
            contador_buzo += 1

    # ── CONTEOS POR ESTILO ───────────────────────────────────────
    match estilo_de_ropa:
        case "deportivo":
            contador_deportivo += 1
        case "casual":
            contador_casual += 1
        case "formal":
            contador_formal += 1

    # ── PROMEDIO GENERAL ─────────────────────────────────────────
    promedio_edad = suma_edades / contador_clientes_total

    # ── PROMEDIO CONDICIONADO — hombre, deportivo, mayor de 40 ───
    # ← CAMBIO 3: bloque entero nuevo
    if genero == "masculino" and estilo_de_ropa == "deportivo" and edad > 40:
        suma_talle_hombre_deportivo_40  += talle_promedio
        contador_hombre_deportivo_40    += 1

    if contador_hombre_deportivo_40 > 0:
        promedio_condicionado = suma_talle_hombre_deportivo_40 / contador_hombre_deportivo_40
    else:
        promedio_condicionado = None

    # ── 12 REGLAS DE RECOMENDACIÓN ───────────────────────────────
    if rango_etario == "Adolescente" and tipo_prenda == "buzo" and estilo_de_ropa != "formal":
        recomendacion = "Buzo Hoodie Oversize con estampa urbana"
        justificacion = "Ideal para el estilo relajado y no formal típico de tu franja etaria."
        cont_rec_1 += 1   # ← CAMBIO 4

    elif rango_etario == "Adulto" and estilo_de_ropa == "formal" and tipo_prenda == "camiseta":
        recomendacion = "Camiseta de vestir de algodón pima, corte recto"
        justificacion = "El corte recto y la tela premium se adaptan a ambientes formales."
        cont_rec_2 += 1   # ← CAMBIO 4

    elif genero == "femenino" and estilo_de_ropa == "casual" and tipo_prenda == "remera" and not es_talle_grande:
        recomendacion = "Remera crop fit con detalle en cuello"
        justificacion = "El corte crop realza la silueta en talles estándar con un look casual y moderno."
        cont_rec_3 += 1   # ← CAMBIO 4

    elif genero == "masculino" and estilo_de_ropa == "deportivo" and tipo_prenda == "camiseta":
        recomendacion = "Camiseta deportiva dry-fit con tecnología transpirable"
        justificacion = "Diseñada para el rendimiento físico y la comodidad en movimiento."
        cont_rec_4 += 1   # ← CAMBIO 4

    elif es_talle_grande and tipo_prenda == "buzo" and estilo_de_ropa == "casual":
        recomendacion = "Buzo amplio de felpa con capucha reforzada, talle especial"
        justificacion = "El corte amplio garantiza comodidad y libertad de movimiento en talles grandes."
        cont_rec_5 += 1   # ← CAMBIO 4

    elif relacion_brazo_torso > 1.3 and tipo_prenda == "remera":
        recomendacion = "Remera de manga larga con puño elastizado"
        justificacion = "Tu proporción brazo/torso indica brazos largos; las mangas ajustables evitan que suban."
        cont_rec_6 += 1   # ← CAMBIO 4

    elif rango_etario == "Niño" and estilo_de_ropa == "deportivo":
        recomendacion = "Conjunto deportivo infantil con tela flexible"
        justificacion = "Las prendas infantiles deportivas priorizan libertad de movimiento y durabilidad."
        cont_rec_7 += 1   # ← CAMBIO 4

    elif rango_etario == "Pre-adolescente" and estilo_de_ropa == "casual" and genero == "otro":  # ← CAMBIO 5: "unisex" → "otro"
        recomendacion = "Remera unisex de algodón con print geométrico"
        justificacion = "El diseño neutro y cómodo es perfecto para la etapa de pre-adolescencia."
        cont_rec_8 += 1   # ← CAMBIO 4

    elif rango_etario == "Adulto" and es_talle_grande and estilo_de_ropa == "formal":
        recomendacion = "Camisa de vestir structured fit en talle especial"
        justificacion = "El corte structured compensa proporciones amplias manteniendo la elegancia formal."
        cont_rec_9 += 1   # ← CAMBIO 4

    elif relacion_brazo_torso < 0.85 and tipo_prenda == "buzo":
        recomendacion = "Buzo con manga 3/4 o manga ranglán"
        justificacion = "La manga ranglán visualmente alarga el brazo cuando la proporción brazo/torso es corta."
        cont_rec_10 += 1   # ← CAMBIO 4

    elif genero == "femenino" and estilo_de_ropa == "formal" and tipo_prenda == "buzo":
        recomendacion = "Buzo blazer de punto fino, color neutro"
        justificacion = "Combina la comodidad del buzo con la sobriedad formal requerida."
        cont_rec_11 += 1   # ← CAMBIO 4

    else:
        recomendacion = "Prenda estándar según tus medidas y preferencias"
        justificacion = "Tu combinación de características es versátil; optamos por una prenda equilibrada."
        cont_rec_12 += 1   # ← CAMBIO 4

    # ── SALIDA POR CLIENTE ───────────────────────────────────────
    print("\n" + "=" * 50)
    print("   RECOMENDACIÓN DE PRENDA PERSONALIZADA")
    print("=" * 50)
    print(f"  Cliente        : {nombre}")
    print(f"  Edad           : {edad} años  →  {rango_etario}")
    print(f"  Altura         : {altura_cm} cm")
    print(f"  Género         : {genero}")        # ← CAMBIO 6: sin .capitalize()
    print(f"  Tipo de prenda : {tipo_prenda}")   # ← CAMBIO 6: sin .capitalize()
    print(f"  Estilo         : {estilo_de_ropa}")# ← CAMBIO 6: sin .capitalize()
    print(f"  Color favorito : {color}")
    print("-" * 50)
    print(f"  Talle estimado      : {talle_final}")
    print(f"  Talle promedio      : {talle_promedio:.1f} cm")
    print(f"  Relación brazo/torso: {relacion_brazo_torso:.2f}")
    print("=" * 50)
    print(f"  PRENDA SUGERIDA : {recomendacion}")
    print(f"  POR QUÉ         : {justificacion}")
    print("=" * 50)

    seguir = input("\n¿Desea ingresar otro cliente? (si / no): ")
    while seguir != "si" and seguir != "no":
        seguir = input("Error, ingrese: (si / no): ")

# ════════════════════════════════════════════════════════════════
# ── ESTADÍSTICAS FINALES — bloque entero nuevo ← CAMBIO 7 ───────
print("\n" + "=" * 50)
print("         ESTADÍSTICAS GENERALES")
print("=" * 50)
print(f"  Total de clientes     : {contador_clientes_total}")
print(f"  Promedio de edad      : {promedio_edad:.1f} años")
print("-" * 50)
print(f"  Niños                 : {contador_niños}")
print(f"  Pre-adolescentes      : {contador_pre_adolescentes}")
print(f"  Adolescentes          : {contador_adolescentes}")
print(f"  Adultos               : {contador_adultos}")
print("-" * 50)
print(f"  Masculino             : {contador_masculino}")
print(f"  Femenino              : {contador_femenino}")
print(f"  Otro                  : {contador_otro}")
print("-" * 50)
print(f"  Camisetas             : {contador_camiseta}")
print(f"  Remeras               : {contador_remera}")
print(f"  Buzos                 : {contador_buzo}")
print("-" * 50)
print(f"  Deportivo             : {contador_deportivo}")
print(f"  Casual                : {contador_casual}")
print(f"  Formal                : {contador_formal}")
print("=" * 50)
print(f"  Cliente más joven     : {minimo_nombre} ({minimo_edad} años)")
print(f"  Cliente mayor         : {maximo_nombre} ({maximo_edad} años)")
if not bandera_mayor_condicionado:
    print(f"  Mayor masc. casual    : {maximo_nombre_condicionado} ({maximo_edad_condicionado} años)")
print("-" * 50)
if promedio_condicionado is not None:
    print(f"  Prom. talle hombre deportivo >40: {promedio_condicionado:.1f} cm")
else:
    print("  Prom. condicionado    : sin datos")
print("=" * 50)
print("   FRECUENCIA DE RECOMENDACIONES")
print("=" * 50)
print(f"  Regla 1  - Buzo Hoodie Adolescente        : {cont_rec_1}")
print(f"  Regla 2  - Camiseta formal adulto          : {cont_rec_2}")
print(f"  Regla 3  - Remera crop femenino            : {cont_rec_3}")
print(f"  Regla 4  - Camiseta dry-fit masculino      : {cont_rec_4}")
print(f"  Regla 5  - Buzo talle grande casual        : {cont_rec_5}")
print(f"  Regla 6  - Remera manga larga brazo largo  : {cont_rec_6}")
print(f"  Regla 7  - Conjunto deportivo niño         : {cont_rec_7}")
print(f"  Regla 8  - Remera unisex pre-adolescente   : {cont_rec_8}")
print(f"  Regla 9  - Camisa formal adulto grande     : {cont_rec_9}")
print(f"  Regla 10 - Buzo ranglán brazo corto        : {cont_rec_10}")
print(f"  Regla 11 - Buzo blazer femenino formal     : {cont_rec_11}")
print(f"  Regla 12 - Prenda estándar (fallback)      : {cont_rec_12}")
print("=" * 50)