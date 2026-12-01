import os


def salvar_estoque():
    with open("estoque.txt", "w") as arquivo:
        for item in movimentacoes['estoque']:
            arquivo.write(item + "\n")
    
    
def carregar_estoque():
    try:
        with open("estoque.txt", "r") as arquivo:
            movimentacoes['estoque'] = [item.strip() for item in arquivo.readlines()]
    
    except FileNotFoundError:
        movimentacoes['estoque'] = []
    
    
def carregar_dados():
    carregar_estoque()

def limpar_tela():
    if os.name =="nt":
        os.system("cls")
    else:
        os.system("clear")
        
       
def menu():
    
    limpar_tela()
    while True:
        
        print("==== MENU ====")
        
        print("\n1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Remover produtos")
        print("4 - Editar produtos")
        print("5 - Sair")
        
        escolha = input("\nEscolha uma opção: ")
        
        if escolha not in opcoes:
            limpar_tela()
            print("Opção inválida.")
        else:
            opcoes[escolha]()


def cadastrar_produto():
    
    limpar_tela()
        
    adproduto = input("Digite o nome do produto que deseja adicionar: ").strip().title()
 
    if adproduto in movimentacoes['estoque']:
        print("Esse produto já foi cadastrado.")
        
    else:
    
        print("Produto adicionado com sucesso.")
        movimentacoes['estoque'].append(adproduto)
        
        salvar_estoque()
        
    input("Para voltar ao menu, pressione ENTER: ")
    limpar_tela()
    
    return
    
def listar_produtos():
    
    limpar_tela()
    
    if not movimentacoes['estoque']:
        print("Não há produtos cadastrados")
        input("Para voltar ao menu, pressione ENTER: ")
        limpar_tela()
        
    else:
        print(f"Quantidade de produtos: {len(movimentacoes['estoque'])}\n")
        for item in movimentacoes['estoque']:
            print(item)
            
        input("\nPara voltar ao menu, pressione ENTER: ")
        limpar_tela()
            
        return
        
        
def remover_produtos():
    
    limpar_tela()
    
    if not movimentacoes['estoque']:
        print("Não há produtos.")
        input("Para voltar ao menu, pressione ENTER: ")
        limpar_tela()
        return
    else: 
        print("Produtos: \n")
        for item in movimentacoes['estoque']:
            print(item)
    
    while True:
        remover = input("\nDigite o produto que deseja remover: ").strip().title()
        if remover not in movimentacoes['estoque']:
            limpar_tela()
            print("O produto não existe na lista.")
            for item in movimentacoes['estoque']:
                print(item)
            continue
        
        else:
            movimentacoes['estoque'].remove(remover)
            print("Produto removido com sucesso.")
            
            salvar_estoque()
            
            input("Para voltar ao menu, pressione ENTER: ")
            limpar_tela()
            return
        
def editar_produtos():
    
    limpar_tela()
    if not movimentacoes['estoque']:
        print("Não há produtos disponíveis para editar.")
        
        input("\nPara voltar ao menu, pressione ENTER: ")
        limpar_tela()
        return
    
    else: 
        print("Produtos: \n")
        for item in movimentacoes['estoque']:
            print(item)
            
        while True:
            
            produto = input("\nDigite o produto que deseja editar: ").strip().title()
            
            if produto in movimentacoes['estoque']:
                
                novo_nome = input("Digite o novo nome: ").strip().title()
                
                if novo_nome in movimentacoes['estoque']:
                    limpar_tela()
                    print("Esse produto já existe. Tente novamente.\n")
                    for item in movimentacoes['estoque']:
                        print(item)
                    continue
                
                indice = movimentacoes['estoque'].index(produto)
                
                movimentacoes['estoque'][indice] = novo_nome
                
                limpar_tela()
                print("Produto atualizado com sucesso.\n")
                
                salvar_estoque()
                
                for item in movimentacoes['estoque']:
                    print(item)
                    
                input("\nPara voltar ao menu, pressione ENTER: ")
                limpar_tela()
                return
            else:
                limpar_tela()
                print("Produto não encontrado.\n")
                for item in movimentacoes['estoque']:
                    print(item)
                continue


def sair():
    
    limpar_tela()
    
    print("Até mais!")
    exit()


movimentacoes = {
    "estoque": []
}


opcoes = {
    "1": cadastrar_produto,
    "2": listar_produtos,
    "3": remover_produtos,
    "4": editar_produtos,
    "5": sair
}

carregar_dados()
menu()
