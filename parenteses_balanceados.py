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


def verificar_parenteses(expressao):
    pilha = Pilha()

    for caractere in expressao:
        if caractere == "(":
            pilha.empilhar(caractere)
        elif caractere == ")":
            if pilha.esta_vazia():
                return False
            pilha.desempilhar()

    return pilha.esta_vazia()


testes = [
    "((A+B) * C)",
    "(A+B))",
    "((A+B)"
]

for expressao in testes:
    if verificar_parenteses(expressao):
        print(f"{expressao} -> Válido")
    else:
        print(f"{expressao} -> Inválido")
