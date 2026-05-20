import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'data', 'escola.db')

def get_connection():
    # TODO: melhorar tratamento de erros aqui
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS alunos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        matricula TEXT UNIQUE NOT NULL,
        curso TEXT NOT NULL
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS notas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        aluno_id INTEGER NOT NULL,
        disciplina TEXT NOT NULL,
        nota REAL NOT NULL,
        semestre TEXT NOT NULL,
        FOREIGN KEY (aluno_id) REFERENCES alunos(id)
    )''')

    alunos = [
        ('Carlos Eduardo Menezes', '2021001', 'Engenharia de Software'),
        ('Ana Paula Ferreira', '2021002', 'Ciência da Computação'),
        ('Rafael Souza Lima', '2021003', 'Sistemas de Informação'),
        ('Juliana Costa Braga', '2021004', 'Engenharia de Software'),
        ('Thiago Almeida Santos', '2021005', 'Ciência da Computação'),
        ('Fernanda Rocha Vieira', '2021006', 'Análise e Desenvolvimento'),
        ('Lucas Pereira Nunes', '2021007', 'Engenharia de Software'),
        ('Mariana Oliveira Cruz', '2021008', 'Sistemas de Informação'),
        ('Bruno Cardoso Feitosa', '2021009', 'Ciência da Computação'),
        ('Patricia Lima Andrade', '2021010', 'Análise e Desenvolvimento'),
        ('Rodrigo Martins Pinto', '2021011', 'Engenharia de Software'),
        ('Camila Torres Ribeiro', '2021012', 'Ciência da Computação'),
        ('Diego Nascimento Leite', '2021013', 'Sistemas de Informação'),
        ('Vanessa Gomes Carvalho', '2021014', 'Engenharia de Software'),
        ('Felipe Barbosa Moura', '2021015', 'Análise e Desenvolvimento'),
    ]

    c.executemany(
        'INSERT OR IGNORE INTO alunos (nome, matricula, curso) VALUES (?,?,?)',
        alunos
    )

    notas_data = [
        (1, 'Algoritmos', 8.5, '2021.1'), (1, 'Banco de Dados', 7.0, '2021.1'),
        (2, 'Algoritmos', 9.0, '2021.1'), (2, 'Estrutura de Dados', 8.0, '2021.2'),
        (3, 'Banco de Dados', 6.5, '2021.1'), (3, 'Redes', 7.5, '2021.2'),
        (4, 'Algoritmos', 9.5, '2021.1'), (4, 'Engenharia de Software', 8.5, '2022.1'),
        (5, 'Cálculo I', 5.5, '2021.1'), (5, 'Banco de Dados', 7.0, '2021.2'),
        (6, 'Programação Web', 8.0, '2022.1'), (6, 'Algoritmos', 7.5, '2021.1'),
        (7, 'Engenharia de Software', 9.0, '2022.1'), (7, 'Redes', 6.0, '2021.2'),
        (8, 'Banco de Dados', 8.5, '2021.2'), (8, 'Algoritmos', 9.0, '2021.1'),
        (9, 'Cálculo I', 6.0, '2021.1'), (9, 'Estrutura de Dados', 7.0, '2021.2'),
        (10, 'Programação Web', 7.5, '2022.1'), (10, 'Algoritmos', 8.0, '2021.1'),
    ]

    c.executemany(
        'INSERT OR IGNORE INTO notas (aluno_id, disciplina, nota, semestre) VALUES (?,?,?,?)',
        notas_data
    )

    conn.commit()
    conn.close()
