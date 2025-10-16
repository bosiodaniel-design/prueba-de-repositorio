
agenda={"natalia": 3541660637, "santino": 3541455200,"enzo":3541422118,"marcelo":3511234500, "delia":3541987456}
print("Bienvenido al diccionario de contactos")
print(" Acá encontraras una agenga con nombres y numeros de teléfono")
while True:
    print("Para buscar contactos ingrese 1 , para agregar contactos ingrese 2, para eliminar contactos ingrese 3, opcion 0 salir ")
    opciones=input("ingrese opcion: ")

    if opciones=="1":#busca un contacto
         nombre=input("nombre del contacto : ")
         if nombre in agenda:
            print(f"El contacto {nombre} tiene el número {agenda[nombre]}")
         else:
             print("Ese contacto no existe." , agenda)

    if opciones=="2":#agrega un contacto a la agenda
            nombre = input("Ingrese el nombre del nuevo contacto: ")
            telefono = input("Ingrese el número de teléfono: ")
            agenda[nombre]=telefono
            print(f"contacto {nombre} fue agregado. :  " ,)
            print(agenda[nombre])
    if opciones=="3":#elimina el contacto
        nombre = input("Ingrese el nombre del contacto que desea eliminar: ")

        if nombre in agenda:
            print(f"El contacto {nombre} tiene el número {agenda[nombre]}")

            confirmacion = input("¿Está seguro que desea eliminarlo : ? (si/no): ").lower()

            if confirmacion == "si":
                del agenda[nombre]  #  acá se borra la clave y su valor
                print(f"El contacto {nombre} fue eliminado ")
            else:
                print("Operación cancelada ")
        else:
            print("Ese contacto no existe." , agenda)
    if opciones=="0":
        break

