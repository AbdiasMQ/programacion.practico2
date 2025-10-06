#5)Implemente una función en Python que use una pila para invertir una lista. 
class Pila: #usamos la clase pila para hacer la funcion
    def __init__(self):
        self.contenido = [] 
    def insertar(self, elemento):  
        self.contenido.append(elemento)  
    def size(self): 
        return len(self.contenido)  
    def esta_vacia(self): 
        return len(self.contenido) == 0 
    def quitar(self):
        if not self.esta_vacia():
            return self.contenido.pop()  
        else:
            print("No se puede quitar elementos de una pila vacía")
            return None

#funcion invertida
def invertir_una_lista(lista:list):
    pila = Pila()
    for elemento in lista:
        pila.insertar(elemento)

    invertida = []
    while not pila.esta_vacia():
        invertida.append(pila.quitar())
    return invertida

lista = [1,2,3,4,5]
resultado =invertir_una_lista(lista)
print('lista que usamos',lista)
print('lista invertida',resultado)
