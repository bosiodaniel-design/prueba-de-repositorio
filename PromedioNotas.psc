
	Algoritmo PromedioNotas
		
		
	    suma <- 0
		
		Escribir "Vamos a calcular tu promedio de 5 materias."
		Para i <- 1 Hasta 5 Hacer
			Escribir "Ingresa la nota ", i, ": "
			Leer nota
			suma <- suma + nota
		FinPara
		
		promedio <- suma / 5
		
		Escribir "Tu promedio es: ", promedio
		
		Si promedio >= 6 Entonces
			Escribir "Estás aprobado."
		SiNo
			Escribir "Estás desaprobado."
		FinSi
FinAlgoritmo
