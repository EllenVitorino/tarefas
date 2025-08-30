from criar_tabela import criar_tabela
from tarefas import (
    criar_tarefa,
    listar_tarefas,
    apagar_nao_feitas,
    marcar_como_feita,
    apagar_por_id
)

def mostrar(tarefas):
    if not tarefas:
        print("Nenhuma tarefa encontrada.")
        return
    for (id_, nome, descricao, data_ini, data_fim, tipo, situacao) in tarefas:
        print(f"[{id_}] {nome} | {situacao} | {tipo} | {data_ini} → {data_fim}")
        if descricao:
            print(f"    - {descricao}")

def menu():
    criar_tabela()
    while True:
        print("\n📋 Agenda de Tarefas")
        print("1 - Criar tarefa")
        print("2 - Listar todas")
        print("3 - Listar só Feitas")
        print("4 - Apagar todas as Não Feitas")
        print("5 - Marcar tarefa como Feita (por ID)")
        print("6 - Apagar tarefa por ID")
        print("0 - Sair")
        op = input("Escolha: ").strip()

        if op == "1":
            nome = input("Nome: ").strip()
            descricao = input("Descrição: ").strip()
            data_inicial = input("Data inicial (YYYY-MM-DD): ").strip()
            data_final = input("Data final (YYYY-MM-DD): ").strip()
            tipo = input("Tipo da tarefa: ").strip()
            situacao = input("Situação (Feito/Não Feito) [padrão: Não Feito]: ").strip() or "Não Feito"
            try:
                new_id = criar_tarefa(nome, descricao, data_inicial, data_final, tipo, situacao)
                print(f"Tarefa criada com ID {new_id}.")
            except ValueError as e:
                print(f"Erro: {e}")

        elif op == "2":
            mostrar(listar_tarefas("todas"))

        elif op == "3":
            mostrar(listar_tarefas("feitas"))

        elif op == "4":
            removidas = apagar_nao_feitas()
            print(f"Removidas {removidas} tarefas Não Feitas.")

        elif op == "5":
            try:
                tarefa_id = int(input("ID da tarefa: ").strip())
                atualizadas = marcar_como_feita(tarefa_id)
                if atualizadas:
                    print("Tarefa marcada como Feita.")
                else:
                    print("ID não encontrado.")
            except ValueError:
                print("ID inválido.")

        elif op == "6":
            try:
                tarefa_id = int(input("ID da tarefa: ").strip())
                removidas = apagar_por_id(tarefa_id)
                if removidas:
                    print("Tarefa apagada.")
                else:
                    print("ID não encontrado.")
            except ValueError:
                print("ID inválido.")

        elif op == "0":
            print("Saindo...")
            break

        else:
            print("❌ Opção inválida.")

if __name__ == "__main__":
    menu()
