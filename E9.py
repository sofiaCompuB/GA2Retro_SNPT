#retroalimentaciong2
#ej9
#PROHRAMA PARA LEER EL NUMERO DE PAYASOS Y MUÑECAS VENDIDOS EN EL ULTIMO PEDIDO
#CALCULE EL PESO TOTAL DEL PAQUETE QUE SERA ENVIADO 
peso_p = 112
peso_m = 75
payasos = int(input("introduce el numero de payasos que se enviara "))
muñecas = int(input("introduce el numero de muñeacas a enviar"))
peso_t = peso_p * payasos + peso_m * muñecas
print("el peso total del paquete es " + str(peso_t))