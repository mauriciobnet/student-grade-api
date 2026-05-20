# student-grade-api

API REST para gerenciamento de notas e alunos, desenvolvida para uso interno em instituições de ensino. Permite cadastrar alunos, buscar por nome ou matrícula, lançar notas e consultar histórico por semestre.

## Tecnologias

- Python 3.10+
- Flask 3.x
- SQLite

## Instalação

```bash
git clone https://github.com/mauriciobnet/student-grade-api
cd student-grade-api
pip install -r requirements.txt
python app.py
```

O banco de dados é criado automaticamente em `data/escola.db` com dados de exemplo na primeira execução.

## Uso

**Listar todos os alunos**
```
GET /alunos/
```

**Buscar aluno por nome ou matrícula**
```
GET /alunos/buscar?nome=Carlos
GET /alunos/buscar?matricula=2021001
```

**Detalhe do aluno com notas**
```
GET /alunos/<id>
```

**Lançar nota**
```
POST /notas/
Content-Type: application/json
{"aluno_id": 1, "disciplina": "Algoritmos", "nota": 8.5, "semestre": "2024.1"}
```

**Login**
```
POST /login
Content-Type: application/json
{"usuario": "admin", "senha": "..."}
```

## Contribuição

Pull requests são bem-vindos. Para mudanças maiores, abra uma issue primeiro para discutir o que você gostaria de alterar. Mantenha os testes atualizados.

---

> ⚠️ Este projeto contém vulnerabilidades intencionais para fins educacionais.
> Não utilize em ambiente de produção.
