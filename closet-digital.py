# CLOSET DIGITAL
# Projeto Final de Estrutura de Dados
# Python 3.x
#
# Estruturas implementadas manualmente:
# - Tabela Hash com encadeamento
# - Árvore AVL
# - Lista duplamente encadeada
# - Pilha encadeada


# ==================================================
# CLASSE ROUPA
# ==================================================

class Roupa:
    def __init__(self, identificador, nome, categoria, cor, estilo):
        self.id = identificador
        self.nome = nome
        self.categoria = categoria
        self.cor = cor
        self.estilo = estilo

    def exibir(self):
        print(f"ID: {self.id}")
        print(f"Nome: {self.nome}")
        print(f"Categoria: {self.categoria}")
        print(f"Cor: {self.cor}")
        print(f"Estilo: {self.estilo}")


# ==================================================
# TABELA HASH
# ==================================================

class NoHash:
    def __init__(self, roupa):
        self.roupa = roupa
        self.proximo = None


class TabelaHash:
    def __init__(self, tamanho=17):
        self.tamanho = tamanho
        self.buckets = [None] * tamanho
        self.quantidade = 0

    def funcao_hash(self, identificador):
        return identificador % self.tamanho

    def buscar(self, identificador):
        posicao = self.funcao_hash(identificador)
        atual = self.buckets[posicao]

        while atual is not None:
            if atual.roupa.id == identificador:
                return atual.roupa

            atual = atual.proximo

        return None

    def inserir(self, roupa):
        if self.buscar(roupa.id) is not None:
            return False

        posicao = self.funcao_hash(roupa.id)

        novo = NoHash(roupa)
        novo.proximo = self.buckets[posicao]
        self.buckets[posicao] = novo

        self.quantidade += 1

        return True

    def remover(self, identificador):
        posicao = self.funcao_hash(identificador)

        atual = self.buckets[posicao]
        anterior = None

        while atual is not None:

            if atual.roupa.id == identificador:

                if anterior is None:
                    self.buckets[posicao] = atual.proximo

                else:
                    anterior.proximo = atual.proximo

                self.quantidade -= 1

                return atual.roupa

            anterior = atual
            atual = atual.proximo

        return None


# ==================================================
# ÁRVORE AVL
# ==================================================

class NoAVL:
    def __init__(self, roupa):
        self.roupa = roupa
        self.esquerda = None
        self.direita = None
        self.altura = 1


class ArvoreAVL:
    def altura(self, no):
        if no is None:
            return 0

        return no.altura

    def atualizar_altura(self, no):
        no.altura = 1 + max(
            self.altura(no.esquerda),
            self.altura(no.direita)
        )

    def fator_balanceamento(self, no):
        if no is None:
            return 0

        return (
            self.altura(no.esquerda)
            - self.altura(no.direita)
        )

    def chave(self, roupa):
        return (roupa.nome.lower(), roupa.id)

    def rotacao_direita(self, y):
        x = y.esquerda
        auxiliar = x.direita

        x.direita = y
        y.esquerda = auxiliar

        self.atualizar_altura(y)
        self.atualizar_altura(x)

        return x

    def rotacao_esquerda(self, x):
        y = x.direita
        auxiliar = y.esquerda

        y.esquerda = x
        x.direita = auxiliar

        self.atualizar_altura(x)
        self.atualizar_altura(y)

        return y

    def inserir(self, no, roupa):

        if no is None:
            return NoAVL(roupa)

        chave_nova = self.chave(roupa)
        chave_atual = self.chave(no.roupa)

        if chave_nova < chave_atual:
            no.esquerda = self.inserir(
                no.esquerda, roupa
            )

        elif chave_nova > chave_atual:
            no.direita = self.inserir(
                no.direita, roupa
            )

        else:
            return no

        self.atualizar_altura(no)

        fator = self.fator_balanceamento(no)

        # Caso esquerda-esquerda
        if fator > 1 and chave_nova < self.chave(no.esquerda.roupa):
            return self.rotacao_direita(no)

        # Caso direita-direita
        if fator < -1 and chave_nova > self.chave(no.direita.roupa):
            return self.rotacao_esquerda(no)

        # Caso esquerda-direita
        if fator > 1 and chave_nova > self.chave(no.esquerda.roupa):
            no.esquerda = self.rotacao_esquerda(no.esquerda)

            return self.rotacao_direita(no)

        # Caso direita-esquerda
        if fator < -1 and chave_nova < self.chave(no.direita.roupa):
            no.direita = self.rotacao_direita(no.direita)

            return self.rotacao_esquerda(no)

        return no

    def buscar(self, no, chave):

        if no is None:
            return None

        chave_atual = self.chave(no.roupa)

        if chave == chave_atual:
            return no.roupa

        if chave < chave_atual:
            return self.buscar(no.esquerda, chave)

        return self.buscar(no.direita, chave)

    def menor_no(self, no):
        atual = no

        while atual.esquerda is not None:
            atual = atual.esquerda

        return atual

    def remover(self, no, chave):

        if no is None:
            return None

        chave_atual = self.chave(no.roupa)

        if chave < chave_atual:
            no.esquerda = self.remover(
                no.esquerda, chave
            )

        elif chave > chave_atual:
            no.direita = self.remover(
                no.direita, chave
            )

        else:

            # Nó sem filho esquerdo
            if no.esquerda is None:
                return no.direita

            # Nó sem filho direito
            if no.direita is None:
                return no.esquerda

            # Nó com dois filhos
            sucessor = self.menor_no(no.direita)

            no.roupa = sucessor.roupa

            no.direita = self.remover(
                no.direita,
                self.chave(sucessor.roupa)
            )

        self.atualizar_altura(no)

        fator = self.fator_balanceamento(no)

        # Caso esquerda-esquerda
        if fator > 1 and self.fator_balanceamento(no.esquerda) >= 0:
            return self.rotacao_direita(no)

        # Caso esquerda-direita
        if fator > 1 and self.fator_balanceamento(no.esquerda) < 0:
            no.esquerda = self.rotacao_esquerda(no.esquerda)

            return self.rotacao_direita(no)

        # Caso direita-direita
        if fator < -1 and self.fator_balanceamento(no.direita) <= 0:
            return self.rotacao_esquerda(no)

        # Caso direita-esquerda
        if fator < -1 and self.fator_balanceamento(no.direita) > 0:
            no.direita = self.rotacao_direita(no.direita)

            return self.rotacao_esquerda(no)

        return no

    def listar_ordenado(self, no):

        if no is not None:

            self.listar_ordenado(no.esquerda)

            no.roupa.exibir()
            print("--------------------")

            self.listar_ordenado(no.direita)


# ==================================================
# LISTA DUPLAMENTE ENCADEADA
# ==================================================

class NoLook:
    def __init__(self, roupa):
        self.roupa = roupa
        self.anterior = None
        self.proximo = None


class Look:
    def __init__(self, nome):
        self.nome = nome
        self.inicio = None
        self.fim = None
        self.quantidade = 0

    def contem_id(self, identificador):
        atual = self.inicio

        while atual is not None:

            if atual.roupa.id == identificador:
                return True

            atual = atual.proximo

        return False

    def inserir_na_posicao(self, roupa, posicao):

        if posicao < 0:
            posicao = 0

        if posicao > self.quantidade:
            posicao = self.quantidade

        novo = NoLook(roupa)

        # Lista vazia
        if self.inicio is None:
            self.inicio = novo
            self.fim = novo

        # Inserir no início
        elif posicao == 0:
            novo.proximo = self.inicio
            self.inicio.anterior = novo
            self.inicio = novo

        # Inserir no final
        elif posicao == self.quantidade:
            novo.anterior = self.fim
            self.fim.proximo = novo
            self.fim = novo

        # Inserir no meio
        else:
            atual = self.inicio
            indice = 0

            while indice < posicao:
                atual = atual.proximo
                indice += 1

            anterior = atual.anterior

            novo.anterior = anterior
            novo.proximo = atual

            anterior.proximo = novo
            atual.anterior = novo

        self.quantidade += 1

        return posicao

    def adicionar_roupa(self, roupa):

        if self.contem_id(roupa.id):
            return False

        self.inserir_na_posicao(
            roupa,
            self.quantidade
        )

        return True

    def remover_roupa(self, identificador):

        atual = self.inicio
        posicao = 0

        while atual is not None:

            if atual.roupa.id == identificador:

                roupa = atual.roupa

                # Atualizar o elemento anterior
                if atual.anterior is None:
                    self.inicio = atual.proximo

                else:
                    atual.anterior.proximo = atual.proximo

                # Atualizar o elemento seguinte
                if atual.proximo is None:
                    self.fim = atual.anterior

                else:
                    atual.proximo.anterior = atual.anterior

                self.quantidade -= 1

                return roupa, posicao

            atual = atual.proximo
            posicao += 1

        return None, -1

    def exibir(self):

        print(f"\nLOOK: {self.nome}")

        if self.inicio is None:
            print("Nenhuma roupa neste look.")
            return

        atual = self.inicio
        indice = 1

        while atual is not None:

            print(
                f"{indice}. {atual.roupa.nome} "
                f"(ID: {atual.roupa.id})"
            )

            atual = atual.proximo
            indice += 1


# ==================================================
# PILHA
# ==================================================

class NoPilha:
    def __init__(self, acao):
        self.acao = acao
        self.proximo = None


class Pilha:
    def __init__(self):
        self.topo = None

    def push(self, acao):
        novo = NoPilha(acao)

        novo.proximo = self.topo
        self.topo = novo

    def pop(self):

        if self.topo is None:
            return None

        acao = self.topo.acao

        self.topo = self.topo.proximo

        return acao

    def vazia(self):
        return self.topo is None


# ==================================================
# APLICAÇÃO
# ==================================================

class ClosetDigital:

    def __init__(self):

        self.hash_roupas = TabelaHash()

        self.avl = ArvoreAVL()
        self.raiz = None

        # Vetor fixo de 100 looks
        self.looks = [None] * 100
        self.quantidade_looks = 0

        self.historico = Pilha()

    # ----------------------------------------------
    # CADASTRO
    # ----------------------------------------------

    def cadastrar_roupa(self, roupa):

        if self.hash_roupas.buscar(roupa.id) is not None:
            return False

        self.hash_roupas.inserir(roupa)

        self.raiz = self.avl.inserir(
            self.raiz,
            roupa
        )

        return True

    # ----------------------------------------------
    # BUSCA
    # ----------------------------------------------

    def buscar_roupa(self, identificador):
        return self.hash_roupas.buscar(identificador)

    # ----------------------------------------------
    # REMOÇÃO DO GUARDA-ROUPA
    # ----------------------------------------------

    def remover_roupa(self, identificador):

        roupa = self.buscar_roupa(identificador)

        if roupa is None:
            return False, "Roupa não encontrada."

        # Não permitir excluir roupa que esteja em um look
        for look in self.looks:

            if look is not None:

                if look.contem_id(identificador):
                    return False, "Remova a roupa dos looks primeiro."

        self.hash_roupas.remover(identificador)

        self.raiz = self.avl.remover(
            self.raiz,
            self.avl.chave(roupa)
        )

        return True, "Roupa removida."

    # ----------------------------------------------
    # CRIAÇÃO DE LOOK
    # ----------------------------------------------

    def criar_look(self, nome):

        if self.quantidade_looks >= 100:
            return False

        look = Look(nome)

        self.looks[self.quantidade_looks] = look

        indice = self.quantidade_looks

        self.quantidade_looks += 1

        return indice

    def obter_look(self, indice):

        if indice < 0 or indice >= self.quantidade_looks:
            return None

        return self.looks[indice]

    # ----------------------------------------------
    # ADICIONAR ROUPA AO LOOK
    # ----------------------------------------------

    def adicionar_ao_look(self, indice, identificador):

        look = self.obter_look(indice)

        roupa = self.buscar_roupa(identificador)

        if look is None:
            return False, "Look não encontrado."

        if roupa is None:
            return False, "Roupa não encontrada."

        if look.contem_id(identificador):
            return False, "Essa roupa já está no look."

        look.adicionar_roupa(roupa)

        # Registrar a operação na pilha
        self.historico.push(
            ("adicionar", indice, roupa, look.quantidade - 1)
        )

        return True, "Roupa adicionada ao look."

    # ----------------------------------------------
    # REMOVER ROUPA DO LOOK
    # ----------------------------------------------

    def remover_do_look(self, indice, identificador):

        look = self.obter_look(indice)

        if look is None:
            return False, "Look não encontrado."

        roupa, posicao = look.remover_roupa(identificador)

        if roupa is None:
            return False, "Roupa não encontrada no look."

        # Registrar a operação na pilha
        self.historico.push(
            ("remover", indice, roupa, posicao)
        )

        return True, "Roupa removida do look."

    # ----------------------------------------------
    # DESFAZER
    # ----------------------------------------------

    def desfazer(self):

        acao = self.historico.pop()

        if acao is None:
            return False, "Não há alterações para desfazer."

        tipo, indice, roupa, posicao = acao

        look = self.obter_look(indice)

        if look is None:
            return False, "Look não encontrado."

        if tipo == "adicionar":

            look.remover_roupa(roupa.id)

        elif tipo == "remover":

            look.inserir_na_posicao(
                roupa,
                posicao
            )

        return True, "Última alteração desfeita."

    # ----------------------------------------------
    # LISTAR LOOKS
    # ----------------------------------------------

    def listar_looks(self):

        if self.quantidade_looks == 0:
            print("Nenhum look cadastrado.")
            return

        print("\nLOOKS CADASTRADOS")

        for i in range(self.quantidade_looks):
            print(f"{i}. {self.looks[i].nome}")

    # ----------------------------------------------
    # TESTE DE CARGA
    # ----------------------------------------------

    def teste_carga(self, quantidade):

        if quantidade <= 0:
            print("Informe uma quantidade positiva.")
            return

        for i in range(quantidade):

            roupa = Roupa(
                100000 + i,
                f"Peca {i:05d}",
                "Teste",
                "Cinza",
                "Teste"
            )

            self.cadastrar_roupa(roupa)

        print(f"\n{quantidade} roupas inseridas.")
        print(
            f"Total de roupas: "
            f"{self.hash_roupas.quantidade}"
        )
        print(
            f"Altura da AVL: "
            f"{self.avl.altura(self.raiz)}"
        )

    # ----------------------------------------------
    # MENU
    # ----------------------------------------------

    def menu(self):

        while True:

            print("\n" + "=" * 38)
            print("          CLOSET DIGITAL")
            print("=" * 38)

            print("1. Cadastrar roupa")
            print("2. Buscar roupa por ID")
            print("3. Listar roupas em ordem alfabética")
            print("4. Remover roupa do guarda-roupa")
            print("5. Criar look")
            print("6. Adicionar roupa a um look")
            print("7. Remover roupa de um look")
            print("8. Exibir um look")
            print("9. Desfazer última alteração")
            print("10. Teste de carga")
            print("0. Sair")

            opcao = input("\nEscolha uma opção: ").strip()

            try:

                # CADASTRAR ROUPA
                if opcao == "1":

                    identificador = int(input("ID: "))

                    nome = input("Nome: ").strip()
                    categoria = input("Categoria: ").strip()
                    cor = input("Cor: ").strip()
                    estilo = input("Estilo: ").strip()

                    if not nome or not categoria:
                        print("Nome e categoria são obrigatórios.")
                        continue

                    roupa = Roupa(
                        identificador,
                        nome,
                        categoria,
                        cor,
                        estilo
                    )

                    if self.cadastrar_roupa(roupa):
                        print("Roupa cadastrada.")

                    else:
                        print("Esse ID já está cadastrado.")

                # BUSCAR ROUPA
                elif opcao == "2":

                    identificador = int(input("ID da roupa: "))

                    roupa = self.buscar_roupa(identificador)

                    if roupa is not None:
                        roupa.exibir()

                    else:
                        print("Roupa não encontrada.")

                # LISTAR ROUPAS
                elif opcao == "3":

                    if self.raiz is None:
                        print("Guarda-roupa vazio.")

                    else:
                        self.avl.listar_ordenado(self.raiz)

                # REMOVER ROUPA
                elif opcao == "4":

                    identificador = int(input("ID da roupa: "))

                    sucesso, mensagem = self.remover_roupa(
                        identificador
                    )

                    print(mensagem)

                # CRIAR LOOK
                elif opcao == "5":

                    nome = input("Nome do look: ").strip()

                    if not nome:
                        print("Digite um nome para o look.")
                        continue

                    indice = self.criar_look(nome)

                    if indice is False:
                        print("Limite de looks atingido.")

                    else:
                        print(f"Look criado. Número: {indice}")

                # ADICIONAR ROUPA AO LOOK
                elif opcao == "6":

                    self.listar_looks()

                    indice = int(input("Número do look: "))

                    identificador = int(input("ID da roupa: "))

                    sucesso, mensagem = self.adicionar_ao_look(
                        indice,
                        identificador
                    )

                    print(mensagem)

                # REMOVER ROUPA DO LOOK
                elif opcao == "7":

                    self.listar_looks()

                    indice = int(input("Número do look: "))

                    identificador = int(input("ID da roupa: "))

                    sucesso, mensagem = self.remover_do_look(
                        indice,
                        identificador
                    )

                    print(mensagem)

                # EXIBIR LOOK
                elif opcao == "8":

                    self.listar_looks()

                    indice = int(input("Número do look: "))

                    look = self.obter_look(indice)

                    if look is None:
                        print("Número de look inválido.")

                    else:
                        look.exibir()

                # DESFAZER
                elif opcao == "9":

                    sucesso, mensagem = self.desfazer()

                    print(mensagem)

                # TESTE DE CARGA
                elif opcao == "10":

                    quantidade = int(
                        input("Quantidade de roupas para inserir: ")
                    )

                    self.teste_carga(quantidade)

                # SAIR
                elif opcao == "0":

                    print("Encerrando o programa.")
                    break

                else:
                    print("Opção inválida.")

            except ValueError:
                print("Entrada inválida. Digite um número quando solicitado.")


# ==================================================
# INICIAR PROGRAMA
# ==================================================

if __name__ == "__main__":

    sistema = ClosetDigital()

    sistema.menu()
