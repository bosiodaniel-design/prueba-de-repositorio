print("Hola, ingresa una palabra: ")
x = input()

vocales = ['a', 'e', 'i', 'o', 'u']

for v in vocales:
    cantidad = x.lower().count(v)
    print("La cantidad de", v, "es:", cantidad)
