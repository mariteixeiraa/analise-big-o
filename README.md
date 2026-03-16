# Análise de Complexidade de Algoritmos – Big O

Este repositório contém a implementação e análise de algoritmos em Python com foco na classificação da complexidade de tempo utilizando a notação Big-O.

---

# Exercício 1

**Complexidade:** O(1)

**Justificativa:**  
O algoritmo apenas verifica se a lista está vazia e retorna o primeiro elemento. Essas operações são realizadas em tempo constante e não dependem do tamanho da lista.
---

# Exercício 2

**Complexidade:** O(n)

**Justificativa:**  
O algoritmo percorre todos os elementos da lista utilizando um laço `for`. Como o número de iterações depende diretamente do tamanho da lista, o tempo de execução cresce proporcionalmente ao número de elementos.

---

# Exercício 3

**Complexidade:** O(log n)

**Justificativa:**  
A busca binária divide a lista ao meio a cada iteração. Isso reduz o espaço de busca, fazendo com que o número de operações cresça de forma logarítmica em relação ao tamanho da entrada.

---

# Exercício 4

**Complexidade:** O(n²)

**Justificativa:**  
O algoritmo utiliza dois laços aninhados para verificar combinações de elementos da lista. No pior caso, todos os pares possíveis precisam ser comparados, resultando em crescimento quadrático.

---

# Exercício 5

**Complexidade:** O(n²)

**Justificativa:**  
O primeiro bloco percorre a lista uma vez, resultando em O(n). Já o segundo bloco possui dois laços aninhados que percorrem todos os pares de elementos, resultando em O(n²). Considerando o termo dominante, a complexidade final é O(n²).

---

# Exercício 6

**Complexidade:** O(log n)

**Justificativa:**  
A variável utilizada no laço é multiplicada por 2 a cada repetição (`i *= 2`). Isso faz com que o número de iterações cresça de forma logarítmica em relação ao valor de entrada.

---

# Exercício 7

**Complexidade:** O(2ⁿ)

**Justificativa:**  
O algoritmo de Fibonacci recursivo realiza duas chamadas recursivas para cada chamada principal. Isso gera uma árvore de chamadas que cresce exponencialmente à medida que `n` aumenta.

---

# Exercício 8

**Complexidade:** O(n²)

**Justificativa:**  
O algoritmo Bubble Sort utiliza dois laços aninhados para comparar e trocar elementos da lista. No pior caso, todos os elementos precisam ser comparados várias vezes, resultando em complexidade quadrática.

---

# Exercício 9

**Complexidade:** O(n³)

**Justificativa:**  
A multiplicação de matrizes apresentada utiliza três laços aninhados, cada um percorrendo `n` posições. Isso resulta em aproximadamente `n × n × n` operações no pior caso.

---

# Exercício 10

**Complexidade:** O(n log n)

**Justificativa:**  
O Merge Sort divide a lista em partes menores até chegar em listas de tamanho 1, o que gera aproximadamente `log n` níveis de divisão. Em cada nível ocorre a etapa de intercalação, que percorre todos os elementos da lista, resultando em complexidade O(n log n).

---

# Linguagem utilizada

Python 

---
