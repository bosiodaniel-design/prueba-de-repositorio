#1- Conversión de temperaturas: Escribir un programa que convierta una temperatura dada en grados Celsius a Fahrenheit y Kelvin.

print("BIENVENIDO AL CONVERSOR DE TEMPERATURA")
celsius=input("ingrese la temperatura en grados Celsius : ")
fahrenheit=float(celsius) * 9/5 + 32
print("el equivalente en grados fahrenheit es  : ",(fahrenheit))
kelvin=float(celsius) * 5/9
print("el equivalente en Kelvin es  : ",round(kelvin,2))
