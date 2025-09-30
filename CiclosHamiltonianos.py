def dirac(arestas, n): # n é o n° de vertic.
    if n < 3:
        print("O grafo precisa ter pelo menos 3 vértices para o satisfazer o Teorema de Dirac.")
        return False
    
    graus = [0] * n  #essa lista armazena o grau de cada vértice
    for u, v in arestas:
        graus[u] += 1
    
    grau_minimo = min(graus)
    condicao = grau_minimo >= n/2 # O TEOREMA DIZ Q: TODOS OS GRAUS DOS VERT. TEM Q SER > N/2, ENT O GRAU MIN TEM Q SER MAIOR Q ISSO
    
    print(f"Grau mínimo: {grau_minimo}")
    print(f"n/2 = {n/2}")
    if condicao:
        print("Satisfaz o Teorema de Dirac")
        print()
    else:
        print("Não satisfaz o Teorema de Dirac")
        print()

    return condicao


grafoA = [
    (0, 1), (0, 2), (0, 5), (0, 6),
    (1, 0), (1, 2), (1, 3), (1, 5),
    (2, 0), (2, 1), (2, 3), (2, 4),
    (3, 1), (3, 2), (3, 4), (3, 6),
    (4, 2), (4, 3), (4, 5), (4, 6),
    (5, 0), (5, 1), (5, 4), (5, 6),
    (6, 0), (6, 3), (6, 4), (6,5)]

grafoB = [
    (0, 1), (0, 2), (0, 5), (0, 6),
    (1, 0), (1, 2), (1, 3), (1, 5),
    (2, 0), (2, 1), (2, 3),
    (3, 1), (3, 2), (3, 4), (3, 6),
    (4, 3), (4, 5), (4, 6),
    (5, 0), (5, 1), (5, 4), (5, 6),
    (6, 0), (6, 3), (6, 4), (6, 5)
]

grafoC = [
    (0, 1), (0, 2), (0, 5), (0, 6),
    (1, 0), (1, 2),
    (2, 0), (2, 1), (2, 3),
    (3, 2), (3, 4),
    (4, 3), (4, 5), (4, 6),
    (5, 0), (5, 4), (5, 6),
    (6, 0), (6, 4), (6, 5)
]

grafoD = [
    (0, 1), (0, 2), (0, 5), (0, 6),
    (1, 0), (1, 2),
    (2, 0), (2, 1), (2, 3),
    (3, 2), (3, 4),
    (4, 3), (4, 5),
    (5, 0), (5, 4), (5, 6),
    (6, 0), (6, 5)
]


#print("Grafo A")
#dirac(grafoA, 7)
#
#print("Grafo B")
#dirac(grafoB, 7)
#
#print("Grafo C")
#dirac(grafoC, 7)
#
#print("Grafo D")
#dirac(grafoD, 7)

# Bondy e Chvtal:
'''
REQUISITOS:
Grafo deve ter ordem (qtd de vértices) >= 3
dois vértices não adjacentes (não são vizinhos, ligados por aresta) 'u' e 'v' 
em que d(u) + d(v) >= n (ordem n do grafo) (distancia,  caminho de menor comprimento)

G é Hamiltoniano se e somente se G + uv for hamiltoniano.

CONCLUSÃO:
Consiste em recursivamente observar pares ordenados de vértices não adjacentes e que,
caso a soma dos graus desse vértice seja >= n, liga eles dois. Quando todos forem
ligados, terá um fecho, denotado por [G]. Se [G] for hamiltoniano, G também será.
'''

#Passo 1: Criar lógica de fecho.

def fechoDoGrafo(arestas, n):
    """
    Calcula o fecho de um grafo G.
    Retorna uma lista de arestas canônicas (ex: (0,1), (1,2)...) sem duplicatas.
    """
    if n < 3:
        return []

    # Cria uma lista inicial de arestas únicas
    fecho_arestas = []
    for u, v in arestas:
        aresta_canonica = tuple(sorted((u, v)))
        if aresta_canonica not in fecho_arestas:
            fecho_arestas.append(aresta_canonica)

    # Loop principal para adicionar novas arestas até que o fecho esteja completo
    while True:
        nova_aresta_adicionada = False
        
        # Recalcula os graus a cada iteração
        graus = [0] * n
        for u, v in fecho_arestas:
            graus[u] += 1
            graus[v] += 1
        
        # Verifica todos os pares de vértices não adjacentes
        for u in range(n):
            for v in range(u + 1, n):
                aresta_a_checar = tuple(sorted((u, v)))
                
                if aresta_a_checar not in fecho_arestas:
                    # Aplica a condição de Bondy-Chvátal
                    if graus[u] + graus[v] >= n:
                        fecho_arestas.append(aresta_a_checar)
                        nova_aresta_adicionada = True

        # Se nenhuma aresta foi adicionada na passagem inteira, o fecho está pronto
        if not nova_aresta_adicionada:
            break
            
    return fecho_arestas

def isCompleto(arestas_canonica, n):
    """
    Verifica se uma lista de arestas canônicas forma um grafo completo.
    """
    if n < 3:
        return False
        
    # Número de arestas em um grafo completo com n vértices
    max_arestas_possiveis = n * (n - 1) / 2
    
    print(f"\n--- Verificando se o fecho é completo ---")
    print(f"O fecho possui {len(arestas_canonica)} arestas.")
    print(f"Um grafo completo com {n} vértices teria {int(max_arestas_possiveis)} arestas.")
    
    if len(arestas_canonica) == max_arestas_possiveis:
        print("Resultado: O fecho É um grafo completo.")
        return True
    else:
        print("Resultado: O fecho NÃO é um grafo completo.")
        return False

def bondyChvtal(arestas, n):
    """
    Função principal que aplica o Teorema de Bondy-Chvátal.
    """
    print("1. Calculando o fecho do grafo...")
    arestas_canonicas_do_fecho = fechoDoGrafo(arestas, n)
    
    print("\n2. Verificando se o fecho é completo...")
    eh_completo = isCompleto(arestas_canonicas_do_fecho, n)
    
    print("\n--- Conclusão Final ---")
    if eh_completo:
        return "O grafo É HAMILTONIANO, pois seu fecho é um grafo completo."
    else:
        return "INCONCLUSIVO. O fecho não é completo, portanto este teorema não pode afirmar se o grafo é ou não Hamiltoniano."


# print(bondyChvtal(grafoA, 7))
# print(bondyChvtal(grafoB, 7))
# print(bondyChvtal(grafoC, 7))
# print(bondyChvtal(grafoD, 7))


def ore(arestas, n):
    if n < 3:
        print("O grafo precisa ter pelo menos 3 vértices para satisfazer o Teorema de Ore.")
        return False
    
    # Oq o set faz: impede a adição de arestas duplicadas
    # Por exemplo:
    # a = set()
    # a.add(1)
    # a.add(2)
    # a.add(1)
    # a = {1, 2}
    arestas_normalizadas = set()
    for u, v in arestas:
        if u != v:
            # Aqui eu tô organizando a tupla atual pelo valor menor primeiro e o valor maior segundo
            # Assim:  (0, 1) ~> (0, 1) e (1, 0) ~> (0, 1), evitando duplicatas
            arestas_normalizadas.add((min(u, v), max(u, v)))
    
    # Calcular graus das arestas já normalizadas
    graus = [0] * n
    for u, v in arestas_normalizadas:
        # Adiciona 1 grau pra cada vértice da tupla
        graus[u] += 1
        graus[v] += 1
    
    # Verificar pares não adjacentes
    for u in range(n):
        # Pega o primeiro vértice u e compara com todos os outros vértices v
        for v in range(u + 1, n):
            # Se o par u, v não estiver nas arestas normalizadas, eles não são adjacentes
            if (u, v) not in arestas_normalizadas:
                if graus[u] + graus[v] < n:
                    print(f"Vértices não adjacentes {u} e {v} têm soma dos graus {graus[u]} + {graus[v]} = {graus[u] + graus[v]}, menor que {n}.")
                    print("Não satisfaz o Teorema de Ore.")
                    print()
                    return False
    
    print("Satisfaz o Teorema de Ore.")
    print()
    return True

print("Grafo A")
ore(grafoA, 7)
print("Grafo B")
ore(grafoB, 7)
print("Grafo C")
ore(grafoC, 7)
print("Grafo D")
ore(grafoD, 7)