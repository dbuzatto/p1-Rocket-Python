def completar_tarefa(tarefas, indice_tarefa):
    indice_tarefa_ajustado = int(indice_tarefa) - 1
    if 0 <= indice_tarefa_ajustado < len(tarefas):
        tarefas[indice_tarefa_ajustado]["completa"] = True
        print(f"Tarefa {indice_tarefa} marcada como completa.")
    else:
        print("Tarefa não encontrada. Por favor, verifique o número e tente novamente.")
    return