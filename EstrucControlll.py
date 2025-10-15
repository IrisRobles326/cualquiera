#ingrese tres numeros y verifique cual es el mayor, al final mostrar numeros.
num1=int (inpunt ( "ingrese el primer numero"))
num2=int (inpunt ( "ingrese el seundo numero"))
num3=int (inpunt ( "ingrese el tercer numero"))

if num1>num2 and num1 >num3:
    mayor = num1 
    else:
    if num2>num3:
        mayor =num2
    else:
        mayor = num3
print ("el mayores" ,  mayor )
if num1>num2 and num1 >num3:
    mayor = num1
elif num2>num3:
        mayor =num2
else:
        mayor = num3
print ("el mayor es:" ,  (mayor ))

