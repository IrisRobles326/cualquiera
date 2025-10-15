Algoritmo ejercicio3
	Definir tarea Como Caracter
	definir contador Como Entero
	contador = 0
	Escribir  " Ingrese la tarea "
	leer tarea
	Mientras tarea <> " fin " Hacer
		contador<- contador + 1
		Escribir " Ingrese la tarea, para terminar ingresar la palabra fin "
		Leer  tarea 
		contador = contador + 1
	FinMientras
	Escribir " la cantidad de tarea es  " , contador
FinAlgoritmo
