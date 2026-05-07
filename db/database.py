import sqlite3


def get_connection():
    conn = sqlite3.connect("cinemas.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS unidades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cidade TEXT NOT NULL,
            estado TEXT NOT NULL,
            bairro TEXT NOT NULL,
            num_salas INTEGER NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS filmes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            duracao INTEGER NOT NULL,
            classificacao TEXT NOT NULL,
            genero TEXT NOT NULL,
            sinopse TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sessoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            unidade_id INTEGER NOT NULL,
            filme_id INTEGER NOT NULL,
            data TEXT NOT NULL,
            horario TEXT NOT NULL,
            sala INTEGER NOT NULL,
            FOREIGN KEY (unidade_id) REFERENCES unidades(id),
            FOREIGN KEY (filme_id) REFERENCES filmes(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vendas_ingresso (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sessao_id INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,
            FOREIGN KEY (sessao_id) REFERENCES sessoes(id)
        )
    """)

    conn.commit()
    return conn
