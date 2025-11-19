def potencia(base, exponente):
    if exponente == 0:
        return 1
    else:
        return base * potencia(base, exponente - 1)

i = input("Ingrese la base: ")
j = input("Ingrese el exponente: ")
print(potencia(int(i), int(j)))
