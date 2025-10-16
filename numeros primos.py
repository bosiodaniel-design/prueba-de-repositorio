print("aca vamos a verificar que numeros son primos y cuales no del 1 al 100")

num=0
contador=0
for numero in range(1,100):
    if numero%2==0:#resto de cero pares
        contador=contador+1
        print(f"los numeros son pares : ",numero)
    if numero%2!=0:#resto distinto de cero primos

        contador=contador+1
        print(f"los numeros  son primos : ",numero)




