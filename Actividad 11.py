Estudiante = {}

Cantidad = int(input("Ingresa cantidad de nombres: "))
for i in range(Cantidad):
    print(f"Nombre {i+1}")
    Nombre = input("Ingresa nombre: ")

def quick_sort(lista):
    if len(lista) <= 1:
        return lista

    pivote = lista[0]
    menores = [x for x in lista[1:] if x < pivote]
    iguales = [x for x in lista if x == pivote]
    mayores = [x for x in lista[1:] if x > pivote]

    return quick_sort(menores) + iguales + quick_sort(mayores)

