
#Nombre: Programa para saber si el año dado es bisiesto
#Entradas: 
# El año ingresado por el ususario para determinar si es bisiesto o no
#Salidas:
#  Determina si el año ingresado es un año bisiesto o no
#Proceso:
#  Nos pide dar un año y al darlo nos da un mensaje en donde nos dice si el año ingresado es bisiesto o no es


año = int(input("Ingrese un año: "))
if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
  print(f"El año {año} es bisiesto")
else:
  print(f"El año {año} no es bisiesto")