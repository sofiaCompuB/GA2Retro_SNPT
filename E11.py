#retroalimentaciong2
#ej11
# programa que leea el numero de filas vendidas que  no son del dia 
#despues mostrar el precio habitual de una fila de pan 

barras = int(input("introduce el numero de filas vendidas que no son frescas: " ))
precio = 3.49
descuento = 0.6
coste = barras * precio * (1 - descuento)
print("el coste de una fila fresca es " + str(precio) + "Q")
print("el desceunto sobre una fila no fresca es  " + str(descuento * 100) + "%")
print("el coste final " + str(round(coste, 2)) + "Q")