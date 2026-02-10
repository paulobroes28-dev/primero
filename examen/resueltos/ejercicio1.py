def ejercicio_1():
    numero1 = float(input("Escriba un número: "))
    numero2 = float(input("Escriba otro número: "))

    if numero1 == numero2:
        print('Los dos números son iguales')
    else:
        if numero1 > numero2:
            print(f'Menor: {numero2}',end=';')
        elif numero1 < numero2:
            print(f'Mayor:{numero1}',end=';')

        if numero2 > numero1:
            print(f'Menor: {numero2}',end=';')
        elif numero2 < numero1:
            print(f'Mayor:{numero1}')