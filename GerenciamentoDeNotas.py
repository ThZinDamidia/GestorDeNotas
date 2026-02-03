class GerenciadorDeNomes:
    def __init__(self):
        self.nomes = []

    def adicionar_nome(self, nome):
        """Adiciona um nome à lista, se não existir."""
        if nome not in self.nomes:
            self.nomes.append(nome)
            print(f'Nome "{nome}" adicionado com sucesso.')
        else:
            print(f'O nome "{nome}" já está na lista.')

    def excluir_nome(self, nome):
        """Exclui um nome da lista, se existir."""
        if nome in self.nomes:
            self.nomes.remove(nome)
            print(f'Nome "{nome}" excluído com sucesso.')
        else:
            print(f'O nome "{nome}" não foi encontrado.')

    def procurar_nome(self, nome):
        """Procura um nome na lista e retorna se encontrado ou não, de forma parcial."""
        encontrados = [n for n in self.nomes if nome.lower() in n.lower()]
        if encontrados:
            print(f'Nomes encontrados que correspondem a "{nome}":')
            for nome_encontrado in encontrados:
                print(f'- {nome_encontrado}')
        else:
            print(f'Nenhum nome encontrado com "{nome}".')

    def exibir_nomes(self):
        """Exibe todos os nomes na lista."""
        if not self.nomes:
            print("A lista está vazia.")
        else:
            print("\nLista de Nomes:")
            for nome in self.nomes:
                print(f'- {nome}')

    def exibir_quantidade(self):
        """Exibe a quantidade de nomes na lista."""
        print(f'Quantidade de nomes na lista: {len(self.nomes)}')

    def ordenar_nomes(self, ordem='crescente'):
        """Ordena os nomes da lista em ordem alfabética crescente ou decrescente."""
        if ordem == 'crescente':
            self.nomes.sort()
            print("Lista ordenada em ordem crescente com sucesso.")
        elif ordem == 'decrescente':
            self.nomes.sort(reverse=True)
            print("Lista ordenada em ordem decrescente com sucesso.")
        else:
            print("Ordem inválida. Use 'crescente' ou 'decrescente'.")

    def exibir_maior_menor_nome(self):
        """Exibe o maior e menor nome da lista, com o número de letras."""
        if not self.nomes:
            print("A lista está vazia.")
        else:
            maior_nome = max(self.nomes, key=len)
            menor_nome = min(self.nomes, key=len)
            print(f'O maior nome é "{maior_nome}" com {len(maior_nome)} letras.')
            print(f'O menor nome é "{menor_nome}" com {len(menor_nome)} letras.')

    def editar_nome(self, nome_antigo, nome_novo):
        """Edita um nome na lista, se o nome antigo existir."""
        if nome_antigo in self.nomes:
            index = self.nomes.index(nome_antigo)
            self.nomes[index] = nome_novo
            print(f'Nome "{nome_antigo}" alterado para "{nome_novo}".')
        else:
            print(f'O nome "{nome_antigo}" não foi encontrado.')

    def limpar_lista(self):
        """Limpa todos os nomes da lista."""
        self.nomes.clear()
        print("Todos os nomes foram excluídos da lista.")

    def exibir_menu(self):
        """Exibe o menu de opções com título e detalhes adicionais."""
        titulo = """
        ================================
        GESTOR DE NOMES - Sistema de Gerenciamento
        ================================
        """
        menu = """
        1 - Adicionar Nome
        2 - Excluir Nome
        3 - Procurar Nome
        4 - Exibir Nomes
        5 - Exibir Quantidade de Nomes
        6 - Ordenar Nomes
        7 - Exibir Maior e Menor Nome
        8 - Editar Nome
        9 - Limpar Lista
        10 - Sair
        """
        print(titulo + menu)

    def escolher_opcao(self):
        """Escolhe a opção do menu e executa a ação correspondente."""
        while True:
            self.exibir_menu()
            try:
                opcao = int(input("Escolha uma opção (1-10): "))
                if opcao == 1:
                    nome = input("Digite o nome a ser adicionado: ")
                    self.adicionar_nome(nome)
                elif opcao == 2:
                    nome = input("Digite o nome a ser excluído: ")
                    self.excluir_nome(nome)
                elif opcao == 3:
                    nome = input("Digite o nome (ou parte dele) a ser procurado: ")
                    self.procurar_nome(nome)
                elif opcao == 4:
                    self.exibir_nomes()
                elif opcao == 5:
                    self.exibir_quantidade()
                elif opcao == 6:
                    ordem = input("Digite 'crescente' para ordem crescente ou 'decrescente' para ordem decrescente: ")
                    self.ordenar_nomes(ordem)
                elif opcao == 7:
                    self.exibir_maior_menor_nome()
                elif opcao == 8:
                    nome_antigo = input("Digite o nome a ser editado: ")
                    nome_novo = input("Digite o novo nome: ")
                    self.editar_nome(nome_antigo, nome_novo)
                elif opcao == 9:
                    self.limpar_lista()
                elif opcao == 10:
                    print("Saindo... Até logo!")
                    break
                else:
                    print("Opção inválida! Tente novamente.")
            except ValueError:
                print("Por favor, insira um número válido.")

def main():
    sistema = GerenciadorDeNomes()
    sistema.escolher_opcao()

if __name__ == "__main__":
    main()
