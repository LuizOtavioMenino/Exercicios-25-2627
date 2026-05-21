class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
    def mostrarDados(self):
        print(f"O nome do produto é {self.nome}")
        print(f"O preço do produto é R${self.preco}")


produto1 = Produto("Celular", 5000)
produto1.mostrarDados()