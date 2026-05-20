from database import get_connection

def get_all_alunos():
    conn = get_connection()
    rows = conn.execute('SELECT * FROM alunos').fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_aluno_by_id(aluno_id):
    conn = get_connection()
    row = conn.execute('SELECT * FROM alunos WHERE id = ?', (aluno_id,)).fetchone()
    conn.close()
    return dict(row) if row else None

def get_notas_aluno(aluno_id):
    conn = get_connection()
    rows = conn.execute(
        'SELECT * FROM notas WHERE aluno_id = ? ORDER BY semestre', (aluno_id,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]

def create_aluno(nome, matricula, curso):
    conn = get_connection()
    try:
        conn.execute(
            'INSERT INTO alunos (nome, matricula, curso) VALUES (?, ?, ?)',
            (nome, matricula, curso)
        )
        conn.commit()
        return True
    except Exception:
        return False
    finally:
        conn.close()

def add_nota(aluno_id, disciplina, nota, semestre):
    conn = get_connection()
    conn.execute(
        'INSERT INTO notas (aluno_id, disciplina, nota, semestre) VALUES (?, ?, ?, ?)',
        (aluno_id, disciplina, nota, semestre)
    )
    conn.commit()
    conn.close()
