import random

pedidos = [] #Lista
numeros_pedido_usados = set()

def generar_numero_pedido():
    numero_pedido = random.randint(1000, 9999)  # genera un número entre 1000 y 9999
    if numero_pedido not in numeros_pedido_usados:
        numeros_pedido_usados.add(numero_pedido)
        return numero_pedido

def registrar_pedidos():    
    numero_pedido = generar_numero_pedido()
    print(f"Número de pedido: {numero_pedido}")

    nombre_cliente = input('Ingrese el nombre del cliente: ').strip()
    if not nombre_cliente:
        print('El nombre no puede ir vacío.')
        return
    
    productos = [] #lista
    total = 0

    while True:
        print('\nSeleccione un producto:')
        print('1. Papitas a $3.500')
        print('2. Helados a $1.500')
        print('3. Agua a $2.300')
        print('4. Empanadas a $3.400')
        print('5. Finalizar pedido')

        try:
            opcion = int(input('Ingrese el número del producto: '))
        except ValueError:
            print('Opción inválida.')
            continue

        if opcion == 5:
            break

        match opcion:
            case 1:
                producto, precio = 'Papitas', 3500
            case 2:
                producto, precio = 'Helados', 1500
            case 3:
                producto, precio = 'Agua', 2300
            case 4:
                producto, precio = 'Empanadas', 3400
            case _:
                print('Opción inválida.')
                continue

        productos.append((producto, precio))
        total += precio
        print(f'{producto} agregado (${precio:,})')

    if not productos:
        print('El pedido debe tener al menos un producto.')
        return

    nuevo_pedido = {
        "numero_pedido": numero_pedido,
        "nombre_cliente": nombre_cliente,
        "productos": productos,
        "total": total
    }

    pedidos.append(nuevo_pedido)
    print(f'\nPedido registrado exitosamente. Total: ${total:,}\n')

def consultar_pedido():
    try:
        numero = int(input('Ingrese el número del pedido a consultar: '))
    except ValueError:
        print('Debe ingresar un número válido.')
        return

    for pedido in pedidos:
        if pedido["numero_pedido"] == numero:
            print(f"\nPedido #{numero}")
            print(f"Cliente: {pedido['nombre_cliente']}")
            print("Productos:")
            for prod, precio in pedido["productos"]:
                print(f"  - {prod}: ${precio:,}")
            print(f"Total a pagar: ${pedido['total']:,}\n")
            return

    print('No se encontró ningún pedido con ese número.')

def cancelar_pedido():
    try:
        numero = int(input('Ingrese el número del pedido a cancelar: '))
    except ValueError:
        print('Número inválido.')
        return

    for pedido in pedidos:
        if pedido["numero_pedido"] == numero:
            pedidos.remove(pedido)
            numeros_pedido_usados.remove(numero)
            print('Pedido cancelado correctamente.')
            return

    print('Pedido no encontrado.')

def ver_todos():
    if not pedidos:
        print('No hay pedidos registrados.')
        return

    print('\n--- Todos los pedidos ---')
    for p in pedidos:
        print(f"#{p['numero_pedido']} - {p['nombre_cliente']} - Total: ${p['total']:,}")

def generar_reporte():
    if not pedidos:
        print('No hay pedidos para generar reporte.')
        return

    total_pedidos = len(pedidos)
    total_recaudado = sum(p['total'] for p in pedidos)
    promedio = total_recaudado / total_pedidos
    pedido_mayor = max(pedidos, key=lambda x: x['total'])

    print('\n--- REPORTE DEL DÍA ---')
    print(f'Total de pedidos: {total_pedidos}')
    print(f'Total recaudado: ${total_recaudado:,}')
    print(f'Promedio por pedido: ${promedio:,.2f}')
    print(f'Pedido con valor más alto: #{pedido_mayor["numero_pedido"]} '
        f'(${pedido_mayor["total"]:,}) - Cliente: {pedido_mayor["nombre_cliente"]}')

while True:
    print('\n--- MENU ---')
    print('1. Registrar pedidos.')
    print('2. Consultar pedido por número.')
    print('3. Cancelar pedido.')
    print('4. Ver todos los pedidos.')
    print('5. Generar reporte del día.')
    print('6. Salir.')

    try:
        opcion = int(input('\nIngrese la opción: '))
    except ValueError:
        print('\nIngrese un número de opción válido.')
        continue

    match opcion:
        case 1:
            registrar_pedidos()
        case 2:
            consultar_pedido()
        case 3:
            cancelar_pedido()
        case 4:
            ver_todos()
        case 5:
            generar_reporte()
        case 6:
            print('\nSaliendo del aplicativo...')
            break
        case _:
            print("\nOpción no válida. Intente nuevamente.")
