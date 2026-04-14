#retroalimentaciong2
#ej7
#PROGRAMA QUE PIDA PESO Y ESTATURA 
#CALCULA EL INDICE DE MASA CORPORAL Y MUESTRE EN LA PANTALLA

peso = input ("cual es tu peso en kg")
estatura = input("cual es tu estatura en metros?")
imc = round(float(peso)/float(estatura)**2,2)
print("tu indice de masa corporal es " + str(imc))