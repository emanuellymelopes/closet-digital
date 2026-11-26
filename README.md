# Closet Digital

Aplicação de terminal desenvolvida em Python para organizar roupas e montar looks. O projeto permite cadastrar peças, consultar informações, criar combinações e desfazer alterações recentes.

## Funcionalidades

- Cadastrar, buscar e remover roupas.
- Listar roupas em ordem alfabética.
- Criar looks e adicionar ou remover peças.
- Desfazer a última alteração feita em um look.
- Executar um teste de carga com milhares de roupas e observar a altura da árvore AVL.

## Estruturas de dados

As estruturas são implementadas manualmente, sem utilizar coleções prontas do Python para substituí-las.

| Estrutura | Utilização |
|---|---|
| Tabela hash | Consulta de roupas pelo ID |
| Árvore AVL | Organização e busca de roupas por nome |
| Lista duplamente encadeada | Armazenamento das peças de cada look |
| Pilha | Histórico de alterações para a função de desfazer |

## Tecnologias

- Python 3
- Interface de linha de comando (CLI)

## Como executar

1. Baixe ou clone este repositório.
2. Abra a pasta do projeto no terminal.
3. Execute:

```bash
python closet_digital.py
```

No Windows, se necessário, use:

```bash
py closet_digital.py
```

O menu será exibido no terminal. Digite o número da opção desejada e pressione Enter.

## Objetivo acadêmico

Projeto prático desenvolvido para a disciplina de Estrutura de Dados, com o objetivo de aplicar conceitos de organização, busca, inserção e remoção de dados, além de explorar o funcionamento de estruturas clássicas.

## Observação

O programa funciona pelo terminal e não possui interface gráfica.
