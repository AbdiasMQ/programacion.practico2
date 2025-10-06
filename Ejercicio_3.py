#3)Escriba una función en Python que tenga complejidad O(n) y cuente el número de elementos pares en una lista.
def pares(lista):
    contador = 0  #1accion
    for i  in lista: #n iteraciones
       if i %2 ==0:  #1 por cada iteracion
           contador +=1 # 1 si es par 
    return contador  #1 accion
lista = [1,2,4,3,2]
total = pares(lista)
print('Numero total de pares es de',total)