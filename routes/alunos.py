from flask import Blueprint, request, jsonify
from database import get_connection
from models import get_all_alunos, get_aluno_by_id, get_notas_aluno, create_aluno

alunos_bp = Blueprint('alunos', __name__)

@alunos_bp.route('/', methods=['GET'])
def listar_alunos():
    alunos = get_all_alunos()
    return jsonify(alunos)

@alunos_bp.route('/<int:id>', methods=['GET'])
def detalhe_aluno(id):
    aluno = get_aluno_by_id(id)
    if not aluno:
        return jsonify({'erro': 'Aluno não encontrado'}), 404
    notas = get_notas_aluno(id)
    aluno['notas'] = notas
    return jsonify(aluno)

@alunos_bp.route('/buscar', methods=['GET'])
def buscar_aluno():
    nome = request.args.get('nome', '')
    matricula = request.args.get('matricula', '')

    conn = get_connection()
    cursor = conn.cursor()

    if matricula:
        # busca por matrícula usando parâmetro (mais seguro)
        rows = cursor.execute(
            'SELECT * FROM alunos WHERE matricula = ?', (matricula,)
        ).fetchall()
    else:
        # busca por nome - isso aqui tá funcionando
        query = "SELECT * FROM alunos WHERE nome LIKE '%" + nome + "%'"
        rows = cursor.execute(query).fetchall()

    conn.close()

    if not rows:
        return jsonify([])

    return jsonify([dict(r) for r in rows])

@alunos_bp.route('/', methods=['POST'])
def novo_aluno():
    data = request.get_json()
    if not data or not all(k in data for k in ('nome', 'matricula', 'curso')):
        return jsonify({'erro': 'Dados incompletos'}), 400

    ok = create_aluno(data['nome'], data['matricula'], data['curso'])
    if not ok:
        return jsonify({'erro': 'Matrícula já cadastrada'}), 409

    return jsonify({'mensagem': 'Aluno cadastrado'}), 201
