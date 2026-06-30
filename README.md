# Agenda Web Melhorada

Aplicação web didática criada com **Flask**, **HTML**, **CSS**, **JavaScript**, **Bootstrap** e **SQLite**.

Este projeto é uma evolução de uma agenda simples que armazenava contatos em memória. A nova versão adiciona autenticação, cadastro de usuários, dashboard, menu de navegação, cadastro/listagem de contatos e persistência em banco de dados local.

## Funcionalidades

- Login.
- Cadastro de novo usuário.
- Dashboard simples.
- Menu com:
  - Dashboard;
  - Cadastrar contato;
  - Listar contatos;
  - Logout.
- Cadastro de contatos.
- Listagem de contatos.
- Busca de contatos por nome, e-mail ou telefone.
- Banco SQLite local.
- Uso de comandos SQL simples: `CREATE TABLE`, `INSERT`, `SELECT`.

## Tecnologias

- Python 3.10+
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- Bootstrap 5

## Estrutura do projeto

```text
agenda_web_melhorada/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── instance/
│   └── agenda.db
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── contact_form.html
│   └── contacts.html
└── docs/
    └── DOCUMENTACAO_TECNICA.md
```

## Como executar o projeto

### 1. Acesse a pasta do projeto

```bash
cd agenda_web_melhorada
```

### 2. Crie um ambiente virtual

No macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

No Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Inicialize o banco de dados

```bash
flask --app app init-db
```

Esse comando cria o arquivo:

```text
instance/agenda.db
```

### 5. Execute a aplicação

```bash
python app.py
```

Ou, alternativamente:

```bash
flask --app app run --debug --port 5001
```

### 6. Abra no navegador

Acesse:

```text
http://127.0.0.1:5001
```

## Fluxo de uso

1. Acesse a aplicação no navegador.
2. Clique em **Novo usuário**.
3. Cadastre nome, e-mail e senha.
4. Faça login.
5. No dashboard, clique em **Cadastrar contato**.
6. Cadastre os dados do contato.
7. Acesse **Listar contatos** para consultar os registros salvos.
8. Use **Logout** para sair do sistema.

## Principais rotas

| Rota | Descrição |
|---|---|
| `/login` | Login do usuário |
| `/register` | Cadastro de novo usuário |
| `/dashboard` | Dashboard principal |
| `/contacts/new` | Cadastro de contato |
| `/contacts` | Listagem e busca de contatos |
| `/logout` | Encerramento da sessão |

## Exemplo de cadastro de contato no banco

O projeto usa SQL parametrizado. Exemplo simplificado:

```python
db.execute(
    "INSERT INTO contacts (user_id, name, email, phone, notes, created_at) VALUES (?, ?, ?, ?, ?, ?)",
    (user_id, name, email, phone, notes, created_at),
)
db.commit()
```

## Exemplo de listagem de contatos

```python
contacts = db.execute(
    "SELECT id, name, email, phone, notes, created_at FROM contacts WHERE user_id = ? ORDER BY name ASC",
    (user_id,),
).fetchall()
```

## Observações importantes

- O projeto não envia dados para servidores externos.
- O banco de dados é local e fica na pasta `instance/`.
- O arquivo `agenda.db` é criado automaticamente ou pelo comando `flask --app app init-db`.
- Por segurança, senhas são armazenadas com hash, não em texto puro.
- Este projeto é adequado para fins didáticos e pode ser expandido em sala de aula.

## Documentação técnica

A documentação técnica detalhada está em:

```text
docs/DOCUMENTACAO_TECNICA.md
```
