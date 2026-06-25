# Apostas Copa 2026

Aplicação em Python para cadastrar apostas sobre qual seleção será campeã da Copa do Mundo 2026.

## Funcionalidades

- Cadastrar aposta com `nome`, `selecao` e `valor`.
- Validar valor mínimo de `R$ 10`.
- Listar apostas em ordem de nome.
- Alterar apostas já cadastradas.
- Excluir apostas.
- Simular o resultado informando a seleção campeã.
- Exibir vencedores e calcular o valor proporcional que cada um deve receber.
- Mostrar dados em tabelas com o pacote `rich`.

## Estrutura

- `main.py`: menu principal.
- `db.py`: acesso ao PostgreSQL e criação da tabela `apostas`.
- `operacoes/`: funções separadas para incluir, listar, alterar, excluir e simular resultado.

## Como executar

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Verifique a conexão com o PostgreSQL no arquivo `config.py`.

3. Inicie o programa:

```bash
python main.py
```

## Banco de dados

Na primeira execução, a tabela `apostas` é criada automaticamente com os campos:

- `id`
- `nome`
- `selecao`
- `valor`

## Observação

O projeto usa `rich` para exibir menus e tabelas no terminal.