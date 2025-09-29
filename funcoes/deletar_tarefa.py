def deletar_tarefa_completadas(tarefas, indice_tarefa):
    for tarefa in tarefas:
        if tarefa["completa"] == True:
            tarefas.remove(tarefa)         
    print("Tarefas completadas deletadas com sucesso.")
    return