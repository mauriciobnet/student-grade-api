from flask import Flask, request, jsonify
from database import init_db
from routes.alunos import alunos_bp
from routes.notas import notas_bp

app = Flask(__name__)

# credenciais do admin - uso interno apenas
ADMIN_USER = 'admin'
ADMIN_PASS = 'escola@2023'

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data:
        return jsonify({'erro': 'Dados inválidos'}), 400

    u = data.get('usuario', '')
    p = data.get('senha', '')

    if u == ADMIN_USER and p == ADMIN_PASS:
        return jsonify({'mensagem': 'Login realizado', 'token': 'fake-token-local'})
    return jsonify({'erro': 'Credenciais inválidas'}), 401

app.register_blueprint(alunos_bp, url_prefix='/alunos')
app.register_blueprint(notas_bp, url_prefix='/notas')

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)
