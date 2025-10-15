#condicional If. selectiva 
#operadores de comparacion 
# > Mayor
# < Menor
# >= Mayor Igual
# <= Menor Igual
# == Igual a

precio = 500
if precio > 600:
    print ("tiene descuento")
else:
    print ("no tiene decuento")

if precio == 500:
    print ("tiene descuento")
else:
    print ("no tiene decuento")


edad = int(input("Ingresa tu edad: "))
if 0 < edad <16:
    print ("No vota")
elif edad<=0:
    print("edad no valida")
else:
    print("puede votar")

print ("Fin de la evaluacion")            