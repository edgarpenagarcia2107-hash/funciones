def invertir(cadena):
    return cadena[::-1]

def es_palindromo(cadena):
    cadena = cadena.replace(" ", "").lower()
    return cadena == invertir(cadena)

texto = "Ana"
if es_palindromo(texto):
    print("Es palíndromo")
else:
    print("No es palíndromo")