print("Vamos a calcular tu promedio de 5 materias")
print("Asi sabras en cual estas aprobado ")
print("Recuerda que el promedio minimo es de 6 o más")
num=[]
for i in range(1,6):
    print("nota Numero : " ,i)
    notas = int(input("Ingresa una nota: "))
    num.append(notas)
promedio = (num[0]+num[1]+num[2]+num[3]+num[4])/5
if promedio>=6:
    print("! FELICITACIONES ESTAS APROBADO !")
else:
    print("LO SIENTO NO ESTAS APROBADO !")




