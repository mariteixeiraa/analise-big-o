
"Exercicio 1"
def verificar_primeiro(lista):
    if len(lista) == 0:
        return None
    return lista [0]


"Exercicio 2"
def somar_lista(lista):
    total = 0
    for elemento in lista:
        total += elemento
    return total


"Exercicio 3"
def busca_binaria(lista, alvo):
    esquerda, direita = 0, len(lista) - 1
    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        if lista[meio] == alvo:
            return meio
        elif lista[meio] < alvo:
            esquerda = meio + 1
        else:
             direita = meio - 1
    return -1


"Exercicio 4"
def pares_com_soma(lista, alvo):
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if lista[i] + lista[j] == alvo:
                print(lista[i], lista[j])


"Exercicio 5"
def imprimir_pares_e_soma(lista):
    # Bloco 1: imprime cada elemento
    for i in range(len(lista)):
        print(lista[i])
    # Bloco 2: imprime todos os pares
    for i in range(len(lista)):
        for j in range(len(lista)):
            print(lista[i], lista[j])


"Exercicio 6"
def potencias_de_dois(n):
    i = 1
    while i < n:
        print(i)
        i *= 2


"Exercicio 7"
def fibonacci_recursivo(n):
    if n <= 1:
        return n
    return fibonacci_recursivo(n - 1) + fibonacci_recursivo(n - 2)


"Exercicio 8"
def ordenacao_bolha(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
        return lista
 

"Exercicio 9"
def produto_de_matrizes(A, B, n):
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    return C


"Exercicio 10"
def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    
    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio])
    direita = merge_sort(lista[meio:])

    resultado = []
    i = j = 0
    while i < len(esquerda) and j < len(direita):
        if esquerda[i] <= direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1

    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado



print("Teste Exercicio 1")
print(verificar_primeiro([10,20,30]))

print("\nTeste Exercicio 2")
print(somar_lista([1,2,3,4]))

print("\nTeste Exercicio 3")
lista = [1,2,3,4,5,6,7]
print(busca_binaria(lista,4))

print("\nTeste Exercicio 4")
pares_com_soma([1,2,3,4,5], 6)

print("\nTeste Exercicio 5")
imprimir_pares_e_soma([1,2,3])

print("\nTeste Exercicio 6")
potencias_de_dois(16)

print("\nTeste Exercicio 7")
print(fibonacci_recursivo(6))

print("\nTeste Exercicio 8")
print(ordenacao_bolha([5,2,8,1,3]))

print("\nTeste Exercicio 9")
A = [
    [1,2],
    [3,4]
]

B = [
    [5,6],
    [7,8]
]

print(produto_de_matrizes(A,B,2))

print("\nTeste Exercicio 10")
print(merge_sort([5,3,8,1,2]))