def visualizar_tarefas(tarefas):
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
    else:
        print("\nTarefas Atuais:")
        for indice, tarefa in enumerate(tarefas, start=1):
            status = "✓" if tarefa["completa"] else " "
            print(f"{indice}. [{status}] {tarefa['tarefa']}")
        return