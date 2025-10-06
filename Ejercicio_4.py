
class Pila:
    def __init__(self):
        self.contenido = []  # Definimos el contenido como lista vacía para almacenar los elementos

    def insertar(self, elemento):  # Método que agrega un elemento al final de la pila
        self.contenido.append(elemento)  # Agregamos el elemento a la lista vacia del contenido

    def size(self):  # Método que devuelve el tamaño de la pila
        return len(self.contenido)  # Retorna la cantidad de elementos del contenido

    def esta_vacia(self):  # Método que verifica si la pila está vacía
        return len(self.contenido) == 0 
    
    def quitar(self):  # Método para quitar el último elemento agregado a la pila
        if not self.esta_vacia():  # Si la pila no está vacía
            self.contenido.pop()  # Eliminamos el último elemento de la lista
        else:
            print('No se puede quitar elementos de una pila vacía')  # nos muestra este print si la pila está vacía

    def __str__(self):  # Método que devuelve una representación en cadena de la pila
        return f'Pila con {self.size()} elementos y con Contenido: {self.contenido}'

print('Pruebas de la pila')
pila = Pila()  # Creamos una instancia de Pila
pila.insertar(3)  # Insertamos el número 3
pila.insertar(4)  # Insertamos el número 4
pila.insertar(5)  # Insertamos el número 5
print(pila)  # Mostramos la pila con sus elementos
pila.quitar()  # Quitamos el último elemento agregado (5)
print(pila)  # Mostramos la pila después de quitar un elemento


class Cola:
    def __init__(self):
        self.contenido = []  # definimos lista vacia al contenido

    def encolar(self, elemento):  # Método que agrega un elemento al final de la cola
        self.contenido.append(elemento)  # Se agrega el elemento a la lista 

    def size(self):  # Método que muestra la cantidad de elementos en la cola
        return len(self.contenido)  # devuelve el tamaño de la lista interna

    def esta_vacia(self):  # Método que verifica si la cola está vacía
        if len(self.contenido) != 0: 
            return False  #devuelve false si la cola NO está vacía
        else:
            return True  #devuelve true si la cola está vacía

    def desencolar(self):  # Método que elimina el primer elemento agregado a la cola
        if not self.esta_vacia():  # 
            self.contenido.pop(0)  # Eliminamos el primer elemento de la lista 
        else:
            print('No se puede quitar elementos de una cola vacía')  # Mensaje si la cola está vacía

    def __str__(self):  # Método que devuelve la representación en cadena de la cola
        return f'Cola con {self.size()} elementos y con  Contenido: {self.contenido}' 

print('prueba de la cola')
cola = Cola()  # Creamos una instancia de Cola
cola.encolar(6)  # Insertamos el número 6
cola.encolar(7)  # Insertamos el número 7
cola.encolar(8)  # Insertamos el número 8
print(cola)  # Mostramos la cola con sus elementos
cola.desencolar()  # Quitamos el primer elemento agregado (6)
print(cola)  # Mostramos la cola después de quitar un elemento

