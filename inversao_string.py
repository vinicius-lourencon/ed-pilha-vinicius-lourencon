class Pilha:
    def __init__(self):
        self.itens = []

    def empilhar(self, item):
        self.itens.append(item)

    def desempilhar(self):
        if not self.esta_vazia():
            return self.itens.pop()
        return None

    def esta_vazia(self):
        return len(self.itens) == 0


def inverter_string(texto):
    pilha = Pilha()
    invertida = ""

    for caractere in texto:
        pilha.empilhar(caractere)

    while not pilha.esta_vazia():
        invertida += pilha.desempilhar()

    return invertida


palavra = input("Digite uma palavra: ")
print("Saída Esperada:")
print(inverter_string(palavra))
