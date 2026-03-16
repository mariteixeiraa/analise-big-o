## Análise de Complexidade – Big O

Este repositório contém a implementação e análise de algoritmos em Python com foco na classificação da complexidade de tempo utilizando a notação Big-O.

### Exercício 1

Complexidade: O(1)

Justificativa:  
O algoritmo apenas verifica se a lista está vazia e retorna o primeiro elemento da lista. Essas operações acontecem em tempo constante e não dependem da quantidade de elementos da lista.

### Exercício 2

Complexidade: O(n)

Justificativa:  
O algoritmo percorre todos os elementos da lista utilizando um laço `for`. Como o número de iterações depende diretamente do tamanho da lista, o tempo de execução cresce proporcionalmente ao número de elementos.

### Exercício 3

Complexidade: O(log n)

Justificativa:  
A busca binária divide a lista ao meio a cada iteração. Isso reduz o espaço de busca progressivamente, fazendo com que o número de operações cresça de forma logarítmica em relação ao tamanho da entrada.

### Exercício 4

Complexidade: O(n²)

Justificativa:  
O algoritmo possui dois loops aninhados que percorrem combinações de elementos da lista. No pior caso, todos os pares possíveis precisam ser comparados.

### Exercício 5

Complexidade: O(n²)

Justificativa:  
O primeiro bloco percorre a lista uma vez, resultando em O(n). Já o segundo bloco possui dois loops aninhados que percorrem todos os pares de elementos. Como O(n²) cresce mais rápido que O(n), ele domina a complexidade final.

### Exercício 6

Complexidade: O(log n)

Justificativa:  
A variável do loop é multiplicada por 2 a cada repetição. Isso faz com que o número de iterações cresça de forma logarítmica em relação ao valor de entrada.

### Exercício 7

Complexidade: O(2ⁿ)

Justificativa:  
O algoritmo de Fibonacci recursivo realiza duas chamadas recursivas para cada execução. Isso faz com que o número de chamadas cresça exponencialmente conforme o valor de `n` aumenta.

### Exercício 8

Complexidade: O(n²)

Justificativa:  
O algoritmo Bubble Sort utiliza dois loops aninhados para comparar e trocar elementos da lista. No pior caso, todas as comparações possíveis precisam ser realizadas.

### Exercício 9

Complexidade: O(n³)

Justificativa:  
A multiplicação de matrizes utiliza três loops aninhados, cada um percorrendo `n` posições. Assim, o número total de operações cresce proporcionalmente a `n³`.

### Exercício 10

Complexidade: O(n log n)

Justificativa:  
O Merge Sort divide a lista em partes menores até chegar em listas unitárias. Depois ocorre a etapa de intercalação, que percorre todos os elementos, resultando em complexidade O(n log n).

## Linguagem utilizada

Python
