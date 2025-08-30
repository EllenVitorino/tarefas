from banco import conectar

def criar_tabela():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("DROP TABLE IF EXISTS tarefas")  # apaga a antiga
        cursor.execute("""
            CREATE TABLE tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                descricao TEXT,
                data_inicial TEXT,
                data_final TEXT,
                tipo_tarefa TEXT,
                situacao TEXT CHECK(situacao IN ('Feito', 'Não Feito')) DEFAULT 'Não Feito'
            );
        """)

if __name__ == "__main__":
    criar_tabela()
    print("Tabela recriada com sucesso.")
