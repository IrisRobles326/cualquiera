Algoritmo sin_titulo
	definir nota1 Como Entero
	definir nota2 Como Entero
	Definir nota3 Como Entero
	Definir promedio Como Real
	Escribir  "Ingresar nota1 "
	leer nota1
	Escribir   " ingresar nota2 "
	leer nota2
	Escribir  "ingresar nota3 "
	leer nota3
	promedio<-(nota1 + nota2 + nota3 ) /3
	Si promedio >8 Entonces
		Escribir "Promocionado " 
	SiNo
		Si promedio >6 y promedio < 7.99 Entonces
			Escribir  " Regular "
		SiNo
		
			Escribir  "reprobado"
		Fin Si
	Fin Si
	
FinAlgoritmo
