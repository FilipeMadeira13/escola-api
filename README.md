# Escola API

API REST para gerenciamento de estudantes, cursos e matrículas, desenvolvida com Django e Django REST Framework.

## Funcionalidades

- Cadastro, consulta, atualização e exclusão de estudantes, cursos e matrículas.
- Consulta dos cursos em que um estudante está matriculado.
- Consulta dos estudantes matriculados em um curso.
- Busca e ordenação de estudantes.
- Paginação, versionamento e limite diário de requisições.
- Autenticação por usuário e senha, com permissões por modelo.
- Documentação interativa com Swagger e ReDoc.
- Administração dos registros pelo Django Admin.

## Tecnologias

- Python
- Django
- Django REST Framework
- SQLite
- django-filter
- drf-yasg (Swagger/ReDoc)
- django-cors-headers
- validate-docbr (validação de CPF)
- Faker (dados de exemplo)
- python-dotenv

As versões das dependências estão definidas em `requirements.txt`.

## Execução local

### 1. Clone o repositório

```bash
git clone https://github.com/FilipeMadeira13/escola-api.git
cd escola-api
```

### 2. Prepare o ambiente

Com Python e pip instalados, crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

Linux e macOS:

```bash
source .venv/bin/activate
```

Windows — PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

### 3. Configure as variáveis de ambiente

Gere uma chave para o ambiente local:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Crie um arquivo `.env` na raiz do projeto e insira a chave gerada:

```dotenv
DJANGO_SECRET_KEY='substitua-pela-chave-gerada'
```

O arquivo `.env` é ignorado pelo Git. Não compartilhe sua chave secreta. Sem essa variável, o Django não inicia (nem mesmo os testes).

### 4. Prepare o banco de dados

```bash
python manage.py migrate
```

O projeto utiliza SQLite. O arquivo `db.sqlite3` será criado localmente.

Opcionalmente, popule o banco com dados fictícios:

```bash
python popular_banco_estudantes.py   # 50 estudantes
python popular_banco_cursos.py       # 12 cursos
```

### 5. Crie um usuário

```bash
python manage.py createsuperuser
```

Esse usuário poderá acessar a API e o painel administrativo.

### 6. Inicie o servidor

```bash
python manage.py runserver
```

Acessos locais:

- API: http://127.0.0.1:8000/
- Administração: http://127.0.0.1:8000/admin/
- Documentação Swagger: http://127.0.0.1:8000/swagger/
- Documentação ReDoc: http://127.0.0.1:8000/redoc/

## Autenticação

A API exige autenticação HTTP Basic, com usuário e senha do Django.

Exemplo de consulta com curl, que solicitará a senha:

```bash
curl --user seu_usuario http://127.0.0.1:8000/estudantes/
```

O painel administrativo utiliza o formulário de login do Django.

### Permissões

As permissões seguem as permissões de modelo do Django, inclusive para leitura: para consultar estudantes ou matrículas, o usuário precisa da permissão `view_` do modelo correspondente (por exemplo, `escola.view_estudante`); para criar, alterar ou excluir, das permissões `add_`, `change_` e `delete_`. Superusuários têm todas as permissões. As permissões podem ser atribuídas pelo Django Admin.

Os cursos são exceção: qualquer pessoa pode consultá-los, mesmo sem autenticação, e qualquer usuário autenticado pode criá-los, alterá-los e excluí-los.

### Limite de requisições

| Cliente | Limite |
| --- | --- |
| Não autenticado | 20 requisições por dia |
| Autenticado | 50 requisições por dia |
| Não autenticado em `/matriculas/` | 5 requisições por dia |

Ao atingir o limite, a API responde com `429 Too Many Requests`.

## Endpoints

Os caminhos abaixo são relativos à URL base da API.

| Recurso | Caminho | Métodos |
| --- | --- | --- |
| Estudantes | `/estudantes/` | GET, POST |
| Estudante por ID | `/estudantes/{id}/` | GET, PUT, PATCH, DELETE |
| Cursos | `/cursos/` | GET, POST |
| Curso por ID | `/cursos/{id}/` | GET, PUT, PATCH, DELETE |
| Matrículas | `/matriculas/` | GET, POST |
| Matrícula por ID | `/matriculas/{id}/` | GET |
| Matrículas de um estudante | `/estudantes/{id}/matriculas/` | GET |
| Matrículas de um curso | `/cursos/{id}/matriculas/` | GET |

`PUT` substitui os dados do recurso; `PATCH` atualiza apenas os campos enviados. Matrículas não podem ser alteradas nem excluídas pela API.

### Paginação

As listagens retornam 20 registros por página, no formato:

```json
{
  "count": 50,
  "next": "http://127.0.0.1:8000/estudantes/?page=2",
  "previous": null,
  "results": []
}
```

Use o parâmetro `page` para navegar: `/estudantes/?page=2`.

### Busca e ordenação de estudantes

- Busca por nome ou CPF: `/estudantes/?search=termo`
- Ordenação por nome: `/estudantes/?ordering=nome` (ou `-nome` para ordem decrescente)

### Versionamento

A versão é informada pelo parâmetro `version`. Em `/estudantes/`, a versão `v2` retorna apenas `id`, `nome`, `email` e `numero_celular`:

```bash
curl --user seu_usuario "http://127.0.0.1:8000/estudantes/?version=v2"
```

Sem o parâmetro, é usada a versão padrão, com todos os campos.

### Exemplos de dados para cadastro

Estudante — `POST /estudantes/`:

```json
{
  "nome": "Exemplo",
  "email": "estudante@example.com",
  "cpf": "52998224725",
  "data_nascimento": "2000-01-15",
  "numero_celular": "11 99999-9999"
}
```

Os dados acima são fictícios.

Regras de validação do estudante:

- `cpf`: deve ser um CPF válido (dígitos verificadores corretos), com 11 dígitos sem pontuação, e único no banco.
- `nome`: só pode conter letras — espaços, números e símbolos são rejeitados.
- `numero_celular`: deve seguir o formato `NN NNNNN-NNNN`, com espaço e traço.
- `email`: até 30 caracteres.

Curso — `POST /cursos/`:

```json
{
  "codigo": "PY01",
  "descricao": "Introdução ao Python",
  "nivel": "B"
}
```

O `codigo` deve ter de 3 a 10 caracteres e ser único.

Matrícula — `POST /matriculas/`:

```json
{
  "estudante": 1,
  "curso": 1,
  "periodo": "M"
}
```

Substitua os IDs pelos registros existentes no banco.

### Valores aceitos

| Campo | Código | Significado |
| --- | --- | --- |
| Nível do curso | `B` | Básico |
| Nível do curso | `I` | Intermediário |
| Nível do curso | `A` | Avançado |
| Período da matrícula | `M` | Matutino |
| Período da matrícula | `V` | Vespertino |
| Período da matrícula | `N` | Noturno |

A consulta por estudante retorna a descrição do curso e o nome do período. A consulta por curso retorna os nomes dos estudantes matriculados.

Excluir um estudante ou curso também exclui suas matrículas relacionadas.

## Estrutura do projeto

```text
escola/
├── migrations/       # Histórico de alterações do banco
├── tests/            # Testes automatizados
├── admin.py          # Configuração do painel administrativo
├── models.py         # Estudantes, cursos e matrículas
├── permissions.py    # Permissões de modelo incluindo leitura
├── serializers.py    # Conversão e validação dos dados da API
├── throttles.py      # Limite de requisições das matrículas
├── validators.py     # Validação de CPF, nome e celular
└── views.py          # Operações e consultas da API
setup/
├── settings.py       # Configurações do Django e do DRF
└── urls.py           # Rotas da aplicação e da documentação
manage.py                    # Comandos administrativos
popular_banco_cursos.py      # Popula o banco com cursos de exemplo
popular_banco_estudantes.py  # Popula o banco com estudantes fictícios
requirements.txt             # Dependências do projeto
```

## Verificações

Verifique a configuração do Django:

```bash
python manage.py check
```

Execute os testes:

```bash
python manage.py test
```

Para executar apenas um módulo, classe ou teste:

```bash
python manage.py test escola.tests.test_models
python manage.py test escola.tests.test_cursos.CursosTestCase
```

Os testes ficam em `escola/tests/` e cobrem modelos, serializers, autenticação e os endpoints de estudantes, cursos e matrículas. Eles usam um banco de dados temporário, sem alterar o `db.sqlite3`.

## Ambiente de desenvolvimento

A configuração atual utiliza `DEBUG=True`, SQLite e o servidor local do Django. O CORS libera apenas as origens `http://localhost:8042` e `http://127.0.0.1:8042`.

A publicação em produção exige configuração própria, incluindo `DEBUG=False`, hosts permitidos, gestão de segredos e HTTPS para proteger as credenciais utilizadas pela autenticação HTTP Basic.
