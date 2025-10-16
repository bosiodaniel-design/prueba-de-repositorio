#8-Frecuencia de palabras: Pedir al usuario un texto y contar cuántas veces aparece cada palabra usando un diccionario.
texto=input("Hola ingrese un texto le diremos cuantas veces se repiten las palabras : ")
texto=texto.lower()
palabra = texto.split()
diccionario={}
for i in palabra:
    if i in diccionario:
        diccionario[i]+=1
    else:
        diccionario[i]=1
print("Frecuencia de palabras:")
for i, cantidad in diccionario.items():
    print(f"{i}: {cantidad}")
print(palabra)