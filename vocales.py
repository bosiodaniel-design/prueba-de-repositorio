vocales=["a","e","i","o","u"]
palabra="hola1" #[h,o,l,a,1]
print(range(len(palabra)))
for i in range(0,len(vocales)):
    for p in range(0,len(palabra)):
        if vocales[i] in palabra[p]:
            print("vocal",vocales[i])
            print("posicion",p)





