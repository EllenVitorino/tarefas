from banco import conectar

VALORES_SITUACAO = ("Feito", "Não Feito")

def criar_tarefa(nome, descricao, data_inicial, data_final, tipo_tarefa, situacao="Não Feito"):
    if situacao not in VALORES_SITUACAO:
        raise ValueError("Situação inválida. Use 'Feito' ou 'Não Feito'.")
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO tarefas (nome, descricao, data_inicial, data_final, tipo_tarefa, situacao)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (nome, descricao, data_inicial, data_final, tipo_tarefa, situacao))
        return cursor.lastrowid

def listar_tarefas(somente="todas"):
    query = "SELECT id, nome, descricao, data_inicial, data_final, tipo_tarefa, situacao FROM tarefas"
    if somente == "feitas":
        query += " WHERE situacao = 'Feito'"
    elif somente == "nao_feitas":
        query += " WHERE situacao = 'Não Feito'"
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        return cursor.fetchall()

def apagar_nao_feitas():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tarefas WHERE situacao = 'Não Feito'")
        return cursor.rowcount

def marcar_como_feita(tarefa_id):
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE tarefas
            SET situacao = 'Feito'
            WHERE id = ?
        """, (tarefa_id,))
        return cursor.rowcount

def apagar_por_id(tarefa_id):
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tarefas WHERE id = ?", (tarefa_id,))
        return cursor.rowcount

