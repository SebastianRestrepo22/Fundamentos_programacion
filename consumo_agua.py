consumos = [] #Lista

print("Registro de consumo diario de agua:")
print("Ingrese la cantidad de litros consumidos cada día. Para finalizar el registro, escriba -1.\n")

while True:
    try:
        consumo = float(input("Ingrese consumo del día (litros): "))
    except ValueError:
        print("Debe ingresar un número válido.")
        continue

    if consumo == -1:
        print("\nFinalizando registro...")
        break

    if consumo <= 0:
        print("El valor debe ser mayor que cero.")
        continue

    consumos.append(consumo)

if not consumos:
    print("\nNo se registraron consumos.")
else:
    total_dias = len(consumos)
    promedio = sum(consumos) / total_dias
    maximo = max(consumos)
    minimo = min(consumos)
    dia_max = consumos.index(maximo) + 1
    dia_min = consumos.index(minimo) + 1
    consumos_ordenados = sorted(consumos)

    print("\nINFORME DE CONSUMO")
    print(f"Total de días registrados: {total_dias}")
    print(f"Promedio de consumo: {promedio:.2f} litros")
    print(f"Día con mayor consumo: Día {dia_max} ({maximo} litros)")
    print(f"Día con menor consumo: Día {dia_min} ({minimo} litros)")
    print("\nListado de consumos en orden ascendente:")
    for c in consumos_ordenados:
        print(f" - {c} litros")
