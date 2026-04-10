from task_manager import TaskManager


def main():
    manager = TaskManager()

    while True:
        print("\n1 - Adicionar")
        print("2 - Listar")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            titulo = input("Título: ")
            manager.add_task(titulo)

        elif op == "2":
            tasks = manager.list_tasks()

            if not tasks:
                print("📭 Nenhuma tarefa")
            else:
                for i, t in enumerate(tasks, 1):
                    print(i, "-", t["title"])

        elif op == "0":
            print("👋 Saindo...")
            break

        else:
            print("❌ Opção inválida")


if __name__ == "__main__":
    main()