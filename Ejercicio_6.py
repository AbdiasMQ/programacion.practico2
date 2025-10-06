#6)Escriba una función que verifique si los paréntesis, corchetes y llaves en una expresión están balanceados usando una pila. Ejemplo: "{[()]}" Válido, "{[(])}" → → Inválido.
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

def esta_balanceado(expresion):
    pila = Pila() 
    pares = {')': '(', ']': '[', '}': '{'}  
    for caracter in expresion:
        if caracter in "({[": 
            pila.insertar(caracter)  
        elif caracter in ")}]":  
            if pila.esta_vacia(): 
                return False
            if pila.contenido[-1] == pares[caracter]:  
                pila.quitar()  
            else: 
                return False

    return pila.esta_vacia() 
# Ejemplos de prueba
print(esta_balanceado("{[()]}"))   # True → válido
print(esta_balanceado("{[(])}"))   # False → invalido





