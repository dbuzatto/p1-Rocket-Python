def adicionar_tarefa(tarefas, nome_tarefa):
    
    # tarefa: nome da tarefa
    #completa: indicar se a tarefa foi completa ou não
    tarefa = {"tarefa": nome_tarefa, "completa": False}
    tarefas.append(tarefa)
    print(f'Tarefa "{nome_tarefa}" adicionada com sucesso!')
    return