pacientes = [] #Lista

# Diccionario para contar turnos por servicio
turnos_por_servicio = {
    "Medicina General": 0,
    "Exámenes de Laboratorio": 0,
    "Odontología": 0
}

while True:
    print('\nIngrese el nombre del paciente o si desea salir escriba "FIN".')
    nombre = input('\nIngrese el nombre del paciente: ')

    if nombre.lower() == 'fin':
        print('\nSaliendo del sistema...')
        break
    elif nombre.strip() == '':
        print('\nEl campo no puede ir vacio.')
        continue
    elif not all(c.isalpha() or c.isspace() for c in nombre):
        print('\nEl nombre solo puede contener letras y espacios.')
        continue
        
    motivo_consulta = input('Ingrese el motivo de la consulta: ')

    print('\nSeleccione el servicio:')
    print('1. Medicina General')
    print('2. Exámenes de Laboratorio')
    print('3. Odontología')

    opcion = input('Ingrese el número del servicio: ')
    if opcion == '1':
        servicio = "Medicina General"
    elif opcion == '2':
        servicio = "Exámenes de Laboratorio"
    elif opcion == '3':
        servicio = "Odontología"
    else:
        print('Opción inválida. Paciente no registrado.')
        continue

    #Registrar paciente:
    nuevo_paciente = {
        "nombre": nombre,
        "motivo_consulta": motivo_consulta,
        "servicio": servicio
    }

    pacientes.append(nuevo_paciente)
    turnos_por_servicio[servicio] += 1

    print('Paciente registrado exitosamente. \n')

    #Informe

    if pacientes:
        print('--- Reporte de Turnos ---')
        print(f'Total de turnos: {len(pacientes)}')
        print(f'Primer paciente registrado: {pacientes[0]["nombre"]}')
        print(f'Último paciente registrado: {pacientes[-1]["nombre"]}')

        # Listado alfabético
        nombres_ordenados = sorted([p["nombre"] for p in pacientes])
        print('\nListado alfabético de nombres:')
        for nombre in nombres_ordenados:
            print(nombre)
        
        # Cantidad de turnos por servicio
        print('\nCantidad de turnos por servicio:')
        for servicio, cantidad in turnos_por_servicio.items():
            print(f'{servicio}: {cantidad}')
    else:
        print('No se registraron pacientes.')



    


  