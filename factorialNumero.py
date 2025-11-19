def factorial(n):
    for i in range (1, n):
        n = n * i
    return n

j = int(input("Ingrese un número: "))
print("El factorial de", j, "es", factorial(j))