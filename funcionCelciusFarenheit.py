def caluciusFarenheit(celcius):
    farenheit = celcius * 1.8 + 32
    return farenheit
i = input("Ingrese la temperatura en celcius: ")
print(f"la temperatura {i} en farenheit es {caluciusFarenheit(int(i))}")
