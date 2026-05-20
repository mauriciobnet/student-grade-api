from flask import Blueprint, request, jsonify
from models import get_aluno_by_id, get_notas_aluno, add_nota

notas_bp = Blueprint('notas', __name__)

@notas_bp.route('/<int:aluno_id>', methods=['GET'])
def notas_por_aluno(aluno_id):
    aluno = get_aluno_by_id(aluno_id)
    if not aluno:
        return jsonify({'erro': 'Aluno não encontrado'}), 404

    notas = get_notas_aluno(aluno_id)
    return jsonify({
        'aluno': aluno['nome'],
        'notas': notas
    })

@notas_bp.route('/', methods=['POST'])
def lancar_nota():
    data = request.get_json()
    campos = ('aluno_id', 'disciplina', 'nota', 'semestre')
    if not data or not all(k in data for k in campos):
        return jsonify({'erro': 'Dados incompletos'}), 400

    nota = float(data['nota'])
    if nota < 0 or nota > 10:
        return jsonify({'erro': 'Nota inválida'}), 400

    add_nota(data['aluno_id'], data['disciplina'], nota, data['semestre'])
    return jsonify({'mensagem': 'Nota lançada'}), 201
