# Closet Digital

Aplicação de terminal desenvolvida em Python para cadastrar e consultar roupas, organizar peças em looks e desfazer alterações. O projeto utiliza estruturas de dados clássicas implementadas manualmente.

## Integrantes

- Emanuelly Melo Lopes

## Tema

**Closet Digital — organização de roupas e montagem de looks.**

O sistema permite cadastrar peças, consultar roupas pelo ID, listar roupas em ordem alfabética, criar looks, adicionar ou remover peças e desfazer a última alteração realizada em um look.

## Tecnologias

- Python 3
- Interface de linha de comando (CLI)

## Como executar

1. Instale o Python 3, caso ainda não esteja instalado.
2. Clone ou baixe este repositório.
3. Abra o terminal na pasta do projeto.
4. Execute:

```bash
python closet_digital.py
```

No Windows, se necessário, utilize:

```bash
py closet_digital.py
```

O menu será exibido no terminal. Digite o número da opção desejada e pressione Enter.

## Estruturas de dados utilizadas

As estruturas foram implementadas manualmente com classes e nós próprios. O projeto não utiliza estruturas prontas do Python, como `dict`, `set` ou `collections`, para substituir as estruturas exigidas.

### 1. Tabela hash

**Uso:** cadastro, busca e remoção de roupas pelo ID.

A tabela hash transforma o ID da roupa em um índice de um vetor de tamanho fixo. Quando duas roupas são direcionadas ao mesmo índice, ocorre uma colisão. O projeto trata colisões por encadeamento, mantendo os elementos que compartilham um índice em uma sequência de nós.

**Justificativa:** a tabela hash permite localizar uma roupa pelo ID de forma eficiente, sem precisar percorrer todas as peças cadastradas em condições usuais.

### 2. Árvore AVL

**Uso:** organização das roupas por nome e busca, inserção e remoção de registros.

A AVL é uma árvore binária de busca que mantém seu balanceamento por meio de rotações após inserções e remoções. A chave considera o nome da roupa e seu ID, permitindo diferenciar peças com nomes iguais.

**Justificativa:** a AVL mantém as roupas ordenadas e evita que a árvore fique excessivamente inclinada, preservando operações eficientes mesmo quando há muitos registros.

### 3. Lista duplamente encadeada

**Uso:** armazenamento das roupas que compõem cada look, mantendo a ordem das peças.

Cada nó contém a roupa e referências para o nó anterior e o próximo.

**Justificativa:** a lista permite inserir e remover peças de um look sem deslocar os demais elementos. A ligação nos dois sentidos facilita a navegação e a remoção de nós.

### 4. Pilha

**Uso:** armazenamento das ações realizadas nos looks para permitir desfazer a última alteração.

A pilha segue a regra LIFO (*Last In, First Out*): a última ação registrada é a primeira a ser desfeita.

**Justificativa:** a pilha é adequada para a funcionalidade de desfazer, pois permite recuperar as ações na ordem inversa em que foram realizadas.

## Complexidade das operações

As complexidades abaixo consideram as operações principais das estruturas. Para a tabela hash, o caso médio pressupõe uma boa distribuição dos elementos entre os índices.

| Estrutura | Operação | Melhor caso | Pior caso |
|---|---|---:|---:|
| Tabela hash | Inserção | O(1) | O(n) |
| Tabela hash | Busca | O(1) | O(n) |
| Tabela hash | Remoção | O(1) | O(n) |
| Árvore AVL | Inserção | O(log n) | O(log n) |
| Árvore AVL | Busca | O(log n) | O(log n) |
| Árvore AVL | Remoção | O(log n) | O(log n) |
| Lista duplamente encadeada | Inserção em posição informada | O(1), se a posição já estiver localizada | O(n) |
| Lista duplamente encadeada | Busca ou remoção por ID | O(1), se o nó já estiver localizado | O(n) |
| Pilha | Inserção (*push*) | O(1) | O(1) |
| Pilha | Remoção (*pop*) | O(1) | O(1) |

**Legenda:** `n` representa a quantidade de elementos armazenados na estrutura. Na lista, a complexidade O(1) pressupõe que o nó ou a posição já foi localizado; procurar um elemento por ID exige percorrer a lista.

## Teste de carga

O programa possui uma opção de teste de carga que insere milhares de registros e exibe, no mínimo, a altura da árvore AVL.

O teste permite observar o comportamento da AVL com uma quantidade maior de roupas e verificar se a árvore continua balanceada. A altura deve ser analisada em relação à quantidade de registros inseridos.

**Resultado obtido:** o programa confirmou o total de 3.000 roupas cadastradas e exibiu altura 12 para a árvore AVL.

**Comentário sobre o resultado:** A AVL manteve altura 12 para 3.000 registros, indicando que a árvore permaneceu balanceada e conseguiu armazenar os dados sem apresentar crescimento excessivo da altura. Esse resultado é compatível com o comportamento esperado de uma árvore AVL, cuja altura cresce de forma logarítmica em relação à quantidade de elementos.

## Divisão de tarefas

O projeto foi desenvolvido individualmente, todas as etapas, desde o planejamento, implementação das estruturas de dados, desenvolvimento das funcionalidades, testes e até a documentação.

## Organização do repositório

O arquivo principal do programa é `closet_digital.py`. O README está localizado na raiz do repositório.

## Observação

Projeto prático desenvolvido para a disciplina de Estrutura de Dados, com o objetivo de aplicar conceitos de organização, busca, inserção e remoção de dados, além de explorar o funcionamento de estruturas clássicas.

O programa funciona pelo terminal e não possui interface gráfica.
