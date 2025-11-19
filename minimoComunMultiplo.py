def mcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a
print(mcd(12, 18))
def mcm(a, b):
    return a * b // mcd(a, b)
print(mcm(12, 18))
