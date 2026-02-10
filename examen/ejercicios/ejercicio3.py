def ejercicio_3():
    import math 
    print("Programa convertidor de unidades.")
    cm=int(input("Escriba una distancia en centímetros: "))

    if cm <= 0:
        print('Escriba una distancia mayor que cero.')
    else:
        km = cm  // 100000
        resto = cm % 100000
        mts = resto // 100
        resto = resto % 100
        cms = resto

    unidades=[]
    if km > 0:
        unidades.append(f"{km}km")
    if mts > 0:
        unidades.append(f"{mts}m")
    if cms > 0:
        unidades.append(f"{cms}cm")

    if len(unidades)>1:
        resultado=",".join(unidades[:-1])+" y "+unidades[-1]
    else:
        resultado=unidades[0]

    print(f"{cm} centímetros son {resultado} unidades.")