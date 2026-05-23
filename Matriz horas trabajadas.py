def jornada_trabajo (lunes, martes, miercoles, jueves, viernes):
    horas_totales = lunes + martes + miercoles + jueves + viernes
    if horas_totales > 40:
     Categoria = "Horas extras (sobretiempo)"
    else:
     Categoria = "jornada normal"
    return horas_totales, Categoria
matriz_registro = [
    [8, 8, 8, 8, 8], # Empleado 1       jornada normal
    [7, 7, 7, 8, 8], # Empleado 2       jornada normal
    [9, 9, 9, 9, 9], # Empleado 3       sobretiempo
    [6, 6, 6, 9, 9], # Empleado 4       jornada normal
    [10, 10, 10, 10, 10] # Empleado 5   sobretiempo
    ]
print("Horas trabajadas en la semana:")
print("_"*40)
numero_empleado = 1
for matriz in matriz_registro:
    lunes = matriz[0]
    martes = matriz[1]
    miercoles = matriz[2]
    jueves = matriz[3]
    viernes = matriz[4]
    totales, tipo_jornada_= jornada_trabajo(lunes, martes, miercoles, jueves, viernes)
    print(f"Empleado {numero_empleado}: {totales} horas totales - >{tipo_jornada_}")
    numero_empleado += 1