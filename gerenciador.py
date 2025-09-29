from funcoes.adicionar_tarefa import adicionar_tarefa
from funcoes.visualizar_tarefas import visualizar_tarefas
from funcoes.atualizar_tarefa import atualizar_tarefa
from funcoes.completar_tarefa import completar_tarefa
from funcoes.deletar_tarefa import deletar_tarefa_completadas

tarefas = []

while True:
    print("\nMenu do Gerenciador de Tarefas")
    print("1 - Adicionar Tarefa")
    print("2 - Listar Tarefas")
    print("3 - Atualizar Tarefa")
    print("4 - Completar Tarefa")
    print("5 - Deletar Tarefas Completas")
    print("6 - Sair")
    
    escolha = input("Escolha uma opção: ")
    
    if escolha == '1':
        nome_tarefa = input("Digite o nome da tarefa: ")
        adicionar_tarefa(tarefas, nome_tarefa)
        
    elif escolha == '2':
        visualizar_tarefas(tarefas)
        
    elif escolha == '3':
        visualizar_tarefas(tarefas)
        indice_tarefa = input("Digite o número da tarefa que deseja atualizar: ")
        novo_nome_tarefa = input("Digite o novo nome da tarefa: ")
        atualizar_tarefa(tarefas, indice_tarefa, novo_nome_tarefa)

    elif escolha == '4':
        visualizar_tarefas(tarefas)
        indice_tarefa = input("Digite o número da tarefa que deseja completar: ")
        completar_tarefa(tarefas, indice_tarefa)

    elif escolha == '5':
        deletar_tarefa_completadas(tarefas, indice_tarefa)
        visualizar_tarefas(tarefas)
        
    elif escolha == '6':
        print("Saindo...")
        break
    
print("Operação finalizada.")
