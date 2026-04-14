#retroalimentaciong2
#ej8
#PREGUNTA AL USUARIO UNA CANTIDAD A INVERTIT, INTERES PORCENTUAL ANUAL Y NUMERO DE AÑOS
#Y MUESTRA EN LA PANTALLA

cantidad = float(input("cantidad a invertir?"))
interes = float(input("interes porcentual anual? "))
años = int(input("años?"))
print("capital final: " +str(round(cantidad * (interes / 100 + 1) ** años, 2)))