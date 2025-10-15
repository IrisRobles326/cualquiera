Algoritmo pide5numeros
	Definir May, Men, num Como Real
	Escribir " Ingrese el primer numero "
	leer num
	
	may = num
	men = num
	Para i<-2 Hasta 5 Con Paso 1 Hacer
		escribir "ingrese un numero "
		Leer num
		Si num > may Entonces
			may = num
		Fin si
		si num < men Entonces
			men = num
		Fin si
	Fin para
	Escribir  "el Mayor es " , may
	escribir " el menor es " , men
FinAlgoritmo
