biblioteca={'libro':['curso de python', 'como ganar plata ', 'matematica discreta'],
        'autor':['ivana k', 'juan vago','nadia almada'],
        'año_publicacion':['2025','1810','2020'],
        'disponibilidad':['si','no','si']}
while True:


    print("Hola bienvenidos a la biblioteca")
    print("Elija una opcion   1 registrar libros, 2 disponibilidad,  3 mostrar todos los libros, 4 buscar libro por nombre ", '5 prestar', '6 devolucion ', '7 eliminar ', '8 resumen' )
    opciones=input("ingrese opcion: ")




    if opciones=="1": #registrar libro
        libros=input(" ingrese el nombre del libro: ")
        autor=input("Ingrese el nombre del autor: ")
        year=input("Ingrese el año de publicacion: ")
        disponibilidad=input("estado- disponibilidad: ")
        biblioteca['libro'].append(libros)
        biblioteca['autor'].append(autor)
        biblioteca['año_publicacion'].append(year)
        biblioteca['disponibilidad'].append(disponibilidad)

    if opciones=="2":# disponibilidad
        i=0
        while True:
            if biblioteca['disponibilidad'][i]=='si':
                print(biblioteca['libro'][i])
            if i+1==len(biblioteca['disponibilidad']):
                break
            else:
                i+=1
    if opciones=="3": #muestra todos los libros
        print(biblioteca)
    if opciones=="4":#busca libro por nombre
        busqueda= input(" ingrese el nombre del libro: ")
        for i in range(len(biblioteca['libro'])):
            if busqueda==biblioteca['libro'][i]:
                print('El libro esta en la base de datos ')
    if opciones=="5":#prestar
        busqueda = input(" ingrese el nombre del libro: ")
        for i in range(len(biblioteca['libro'])):
            if busqueda == biblioteca['libro'][i]:
                if biblioteca['disponibilidad'][i]=='no':
                    print('el libro esta preastado')
                else:
                    biblioteca['disponibilidad'][i] ='no'
                    print('cambio realizado correctamente')
    if opciones=="6":#devolver
        busqueda = input(" ingrese el nombre del libro: ")
        for i in range(len(biblioteca['autor'])):
            if  biblioteca['libro'][i] == busqueda:
                biblioteca ['disponibilidad'][i]='si'
    if opciones=="7":#eliminar
        busqueda = input(" ingrese el nombre del libro: ")
        for i in range(len(biblioteca['autor'])):
            if busqueda == biblioteca['libro'][i]:
               del biblioteca ['libro'][i]
               del biblioteca ['disponibilidad'][i]
               del biblioteca ['autor'][i]
               del biblioteca ['año_publicacion'][i]
               print("el libro fue eliminado correctamente")
    if opciones=="8":#resumen
        print('la cantidad total de libros es : ', len(biblioteca['libro']))
        contador_si=0
        contador_no=0
        for i in range(len(biblioteca['disponibilidad'])):
            if biblioteca['disponibilidad'][i]=='si':
                contador_si+=1
            else:
                contador_no+=1
        print("la cantidad disponible es : ", contador_si)
        print("la cantidad no disponible es : ", contador_no)









