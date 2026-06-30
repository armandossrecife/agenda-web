# Documentação Técnica — Agenda Web Melhorada

## 1. Visão geral

A **Agenda Web Melhorada** é uma aplicação web didática desenvolvida com **Python**, **Flask**, **HTML**, **CSS**, **JavaScript**, **Bootstrap** e **SQLite**. Ela evolui o projeto básico `agenda-web`, que armazenava contatos em uma lista Python, para uma versão com autenticação, sessões, dashboard, menu de navegação e persistência em banco de dados local.

O objetivo principal é servir como exemplo para estudantes iniciantes em desenvolvimento web, especialmente alunos do primeiro ano de Ciência da Computação.

## 2. Funcionalidades implementadas

- Login de usuário.
- Cadastro de novo usuário.
- Dashboard simples com total de contatos e últimos contatos cadastrados.
- Menu com as opções:
  - Dashboard;
  - Cadastrar contato;
  - Listar contatos;
  - Logout.
- Cadastro de contatos.
- Listagem de contatos.
- Busca por nome, e-mail ou telefone.
- Persistência dos dados em banco SQLite local.
- Uso de comandos SQL simples, principalmente `INSERT` e `SELECT`.
- Validação básica de formulários com Bootstrap e JavaScript.
- Senhas armazenadas com hash usando `werkzeug.security`.

## 3. Tecnologias utilizadas

| Tecnologia | Uso no projeto |
|---|---|
| Python | Linguagem principal da aplicação |
| Flask | Framework web usado para criar rotas, templates e sessões |
| SQLite | Banco de dados local leve e simples |
| HTML | Estrutura das páginas |
| CSS | Estilização complementar |
| JavaScript | Validação e comportamento básico no frontend |
| Bootstrap | Layout responsivo e componentes visuais |
| Jinja2 | Motor de templates integrado ao Flask |
| Werkzeug | Geração e verificação de hash de senhas |

## 4. Estrutura de diretórios

```text
agenda_web_melhorada/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── instance/
│   └── agenda.db              # Criado automaticamente na execução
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

## 5. Arquitetura geral

A aplicação segue uma arquitetura web simples baseada no padrão **MVC simplificado**:

- **Model / Dados:** tabelas SQLite `users` e `contacts`.
- **View / Interface:** arquivos HTML na pasta `templates/`, estilizados com Bootstrap e CSS próprio.
- **Controller / Rotas:** funções Flask em `app.py`, responsáveis por receber requisições, consultar o banco e renderizar páginas.

Fluxo básico:

```text
Navegador → Rota Flask → Consulta/Inserção SQLite → Template HTML → Resposta ao navegador
```

## 6. Banco de dados

O banco fica em:

```text
instance/agenda.db
```

Ele é criado automaticamente quando a aplicação é executada. Também pode ser criado manualmente com:

```bash
flask --app app init-db
```

### 6.1 Tabela `users`

Armazena os usuários do sistema.

```sql
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    created_at TEXT NOT NULL
);
```

Campos principais:

- `id`: identificador do usuário.
- `name`: nome do usuário.
- `email`: e-mail usado para login.
- `password_hash`: senha protegida por hash.
- `created_at`: data/hora de criação.

### 6.2 Tabela `contacts`

Armazena os contatos cadastrados por cada usuário.

```sql
CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    email TEXT,
    phone TEXT,
    notes TEXT,
    created_at TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users (id)
);
```

Campos principais:

- `id`: identificador do contato.
- `user_id`: usuário dono do contato.
- `name`: nome do contato.
- `email`: e-mail do contato.
- `phone`: telefone do contato.
- `notes`: observações.
- `created_at`: data/hora de criação.

## 7. Exemplos de comandos SQL usados

### 7.1 Cadastro de usuário

```sql
INSERT INTO users (name, email, password_hash, created_at)
VALUES (?, ?, ?, ?);
```

### 7.2 Login

```sql
SELECT * FROM users WHERE email = ?;
```

### 7.3 Cadastro de contato

```sql
INSERT INTO contacts (user_id, name, email, phone, notes, created_at)
VALUES (?, ?, ?, ?, ?, ?);
```

### 7.4 Listagem de contatos

```sql
SELECT id, name, email, phone, notes, created_at
FROM contacts
WHERE user_id = ?
ORDER BY name ASC;
```

### 7.5 Busca de contatos

```sql
SELECT id, name, email, phone, notes, created_at
FROM contacts
WHERE user_id = ?
  AND (name LIKE ? OR email LIKE ? OR phone LIKE ?)
ORDER BY name ASC;
```

## 8. Rotas da aplicação

| Rota | Métodos | Descrição |
|---|---|---|
| `/` | GET | Redireciona para login ou dashboard |
| `/register` | GET, POST | Cadastro de novo usuário |
| `/login` | GET, POST | Login do usuário |
| `/dashboard` | GET | Página inicial após login |
| `/contacts/new` | GET, POST | Cadastro de contato |
| `/contacts` | GET | Listagem e busca de contatos |
| `/logout` | GET | Encerra sessão do usuário |

## 9. Autenticação e sessões

A autenticação usa sessões do Flask:

- Ao fazer login corretamente, o `user_id` é salvo na sessão.
- Rotas protegidas usam o decorador `@login_required`.
- Ao fazer logout, a sessão é limpa com `session.clear()`.

As senhas não são salvas em texto puro. O projeto usa:

```python
from werkzeug.security import generate_password_hash, check_password_hash
```

## 10. Templates HTML

O projeto usa herança de templates com `base.html`:

- `base.html`: layout principal, navbar, mensagens e imports de Bootstrap.
- `login.html`: formulário de login.
- `register.html`: cadastro de usuário.
- `dashboard.html`: visão geral do sistema.
- `contact_form.html`: cadastro de contato.
- `contacts.html`: listagem e busca.

## 11. Frontend

O frontend usa:

- Bootstrap via CDN.
- CSS próprio em `static/css/style.css`.
- JavaScript próprio em `static/js/app.js`.

O JavaScript realiza validação visual dos formulários e limita caracteres inválidos no campo de telefone.

## 12. Segurança e limitações didáticas

O projeto inclui boas práticas básicas:

- Hash de senha.
- Sessões protegidas por `SECRET_KEY`.
- Separação dos contatos por usuário.
- Consultas SQL parametrizadas com `?`, reduzindo risco de SQL Injection.

Limitações intencionais por ser um projeto didático:

- Não possui recuperação de senha.
- Não possui edição ou remoção de contatos.
- Não possui paginação.
- Não usa ORM como SQLAlchemy.
- Usa SQLite local, adequado para estudo e protótipos.

## 13. Possíveis melhorias futuras

- Editar contatos.
- Excluir contatos.
- Paginar a lista de contatos.
- Criar API REST para contatos.
- Usar SQLAlchemy.
- Adicionar testes automatizados.
- Criar perfil de usuário.
- Implementar recuperação de senha.
- Adicionar Docker.
