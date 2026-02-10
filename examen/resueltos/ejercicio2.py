def ejercicio_2():
    print('CONVERTIDOR DE CM A KM, M Y CM')
    cantidad = int(input('Escriba una distancia en centímetros: '))

    if cantidad <= 0:
        print('Escriba una distancia mayor que cero.')
    else:
        km = cantidad  // 100000
        resto = cantidad % 100000
        mts = resto // 100
        resto = resto % 100
        cms = resto

        print(f"{cantidad} centímetros son {km} km {mts} m {cms} cm.")