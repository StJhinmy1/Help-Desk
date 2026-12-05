# Sistema de Chamados

Aplicação web desenvolvida em **Python** com **Flask** para gerenciamento de chamados internos de suporte técnico. 

## Funcionalidades

### Para Usuários (Solicitantes)

* **Autenticação e Cadastro:** Registro e login com senhas criptografadas e encerramento automático de sessão ao fechar a aba do navegador.

* **Abertura de Chamados:** Seleção de categoria do problema, setor solicitante, descrição detalhada e anexo de imagem.

* **Meus Chamados:** Listagem de todas as solicitações abertas pelo usuário com status em tempo real e contador de interações.

* **Detalhes e Histórico:** Visualização completa do chamado, da imagem anexada e da linha do tempo com todas as respostas enviadas pelo suporte.

### Para Administradores (Suporte)

* **Painel de Chamados:** Visão geral de todos os chamados abertos ordenados por data, exibindo solicitante, setor, status e responsável pelo atendimento.

* **Atendimento e Histórico de Respostas:** Tela dedicada para responder chamados, atualizar o status, reclassificar o tópico do problema e manter um histórico cronológico de interações.

* **Gestão de Usuários:** Painel para listar todos os usuários e promover ou rebaixar permissões de Administrador.

### Interface e Experiência

* **Tema Noturno Personalizado:** Identidade visual própria em azul clássico escuro, turquesa e dourado, construída sobre Bootstrap 4.

* **Componentes Customizados:** Menus suspensos e campos de formulário estilizados dinamicamente via JavaScript puro.

* **Alertas Automáticos:** Notificações *flash* de sucesso e erro com fechamento automático após 4 segundos.

## Tecnologias Utilizadas

* **Back-end:** Python 3, Flask, Flask-SQLAlchemy, Flask-Login, Werkzeug

* **Banco de Dados:** SQLite

* **Front-end:** HTML5, Jinja2, CSS3, JavaScript, Bootstrap 4, Font Awesome

## Estrutura do Projeto

```
website/
├── __init__.py          # Factory da aplicação Flask, configuração do banco e Flask-Login
├── auth.py              # Rotas de autenticação (/login, /logout, /sign-up)
├── models.py            # Modelos ORM: User, Ticket e TicketResponse
├── views.py             # Rotas principais, upload de anexos e painel administrativo
├── static/
│   ├── style.css        # Estilização personalizada (paleta noturna)
│   ├── index.js         # Customização dinâmica de inputs e menus suspensos
│   ├── logo.png        # Ícone (favicon) da aplicação
│   └── uploads/         # Diretório gerado automaticamente para imagens anexadas
└── templates/
    ├── base.html            # Layout base, navbar, alertas e controle de sessão
    ├── login.html           # Tela de login
    ├── sign_up.html         # Tela de cadastro
    ├── create_ticket.html   # Formulário de abertura de chamado
    ├── my_tickets.html      # Listagem de chamados do usuário logado
    ├── ticket_detail.html   # Visualização detalhada e histórico do chamado
    ├── tickets.html         # Painel administrativo de todos os chamados
    ├── answer_ticket.html   # Tela de resposta e atualização de status
    └── admin.html           # Gerenciamento de usuários e permissões

```

## Modelo de Dados

O banco de dados SQLite é criado automaticamente na inicialização e possui três tabelas principais:

* **`User`**: Armazena `id`, `email`, `password`, `first_name` e `admin`.

* **`Ticket`**: Armazena `id`, `problem`, `department`, `data`, `date`, `user_id`, `attachment`, `status`, `response` e `handled_by`.

* **`TicketResponse`**: Armazena o histórico de interações (`id`, `message`, `date`, `ticket_id`, `user_id`), vinculado em cascata ao chamado.

## Como Executar o Projeto

### 1. Pré-requisitos

* Python 3.8 ou superior instalado.

### 4. Instale as dependências

```
pip install flask flask-sqlalchemy flask-login werkzeug

```

### 5. Execute a aplicação

```
python main.py

```

Acesse no navegador: `http://127.0.0.1:5000`

## Roadmap

* \[ \] Implementação de grupos especializados e roteamento automático por categoria.

* \[ \] Filtros de busca por status, setor e período no painel de chamados.

* \[ \] Melhorias na criação de contas: contas vinculadas a e-mails reais e recuperação de senha com token.

* \[ \] Prioridadde nos chamados.

* \[ \] Tempo para a solucao do problema.

* \[ \] Permitir que o técnico indique se o problema precisa ser solucionado por terceiros e informe um prazo médio para a solução.

* \[ \] O usuário poderá excluir chamados enviados ou fechá-los caso tenha solucionado o problema sozinho.

* \[ \] Permitir que o usuário responda ao técnico (com um botão de ativar/desativar controlado pelo técnico).\
  \
  \
  \
  \

## Apenas para testes

* **Administrador Mestre Automático:** O primeiro usuário cadastrado no banco de dados recebe automaticamente permissão de Administrador.

* **Abertura em Nome de Terceiros:** Administradores podem abrir chamados selecionando qualquer usuário cadastrado como solicitante.
