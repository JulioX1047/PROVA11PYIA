class Animal:
    def falar(self):
        print("Este animal faz um som genérico.")

class Cachorro:
    def falar(self):
        print("O cachorro está latindo.")

class Gato:
    def falar(self):
        print("O gato está miando.")

# Criando objetos e chamando os métodos
animal = Animal()
cachorro = Cachorro()
gato = Gato()

animal.falar()
cachorro.falar()
gato.falar()
