# Definição da classe Nó
class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

    def mostra_no(self):
        print(self.valor)


# Definição da Árvore Binária de Busca
class ArvoreBinariaBusca:
    def __init__(self):
        self.raiz = None
        self.ligacoes = []

    def inserir(self, valor):
        novo = No(valor)
        # Se a árvore estiver vazia
        if self.raiz is None:
            self.raiz = novo
        else:
            atual = self.raiz
            while True:
                pai = atual

                # Inserir à esquerda
                if valor < atual.valor:
                    atual = atual.esquerda
                    if atual is None:
                        pai.esquerda = novo
                        self.ligacoes.append(f"{pai.valor}->{novo.valor}")
                        return

                # Inserir à direita
                else:
                    atual = atual.direita
                    if atual is None:
                        pai.direita = novo
                        self.ligacoes.append(f"{pai.valor}->{novo.valor}")
                        return


# ---- alterar/inserir ----

# Cria a árvore
arvore = ArvoreBinariaBusca()

# Inserindo os valores (individualmente)
arvore.inserir(50)
arvore.inserir(31)
arvore.inserir(12)
arvore.inserir(11)
arvore.inserir(14)
arvore.inserir(35)
arvore.inserir(34)
arvore.inserir(37)
arvore.inserir(75)
arvore.inserir(70)
arvore.inserir(90)
arvore.inserir(93)

# Exibe as ligações criadas
print("Ligações criadas entre os nós:")
print(arvore.ligacoes)