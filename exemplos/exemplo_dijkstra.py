## Exemplo simples do algoritmo de dijkstra

grafo = {
    'A': {'B': 4, 'C': 2},
    'B': {'D': 5, 'C': 1},
    'C': {'D': 8, 'E': 10},
    'D': {'E': 2, 'F': 6},
    'E': {'F': 3},
    'F': {},
}

def dijkstra(grafo, inicio, destino):
    if inicio not in grafo or destino not in grafo:
        print("Vértice inválido")
        return None

    # Começa com todos os vértice igual a infinito
    distancias = {vertice: float("inf") for vertice in grafo}
    distancias[inicio] = 0

    # Guarda os vértices predecessores
    predecessores = {}

    # Guarda os vértices que ainda não foram visitados
    nao_visitados = list(grafo.keys())

    while nao_visitados:
        # Pega o menor valor do vértice que ainda não foi visitado
        atual = min(nao_visitados, key=lambda v:distancias[v])

        # Se o vértice atual for igual o vértice de destino
        if (atual == destino) or (distancias[atual] == float("inf")):
            break

        # Verifica todos os vizinho adjacentes ao vértice atual
        for vizinho, peso in grafo[atual].items():
            nova_distancia = distancias[atual] + peso

            # Se encontrou um caminho menor que o atual, atualiza
            if nova_distancia < distancias[vizinho]:
                distancias[vizinho] = nova_distancia
                predecessores[vizinho] = atual

        # Marca o vértice como visitado
        nao_visitados.remove(atual)

    if distancias[destino] == float("inf"):
        return None

    # Reconstrói o caminho de trás pra frente
    menor_caminho = []
    passo = destino

    while passo != inicio:
        menor_caminho.insert(0, passo)
        passo = predecessores[passo]

    menor_caminho.insert(0, inicio)

    return distancias[destino], menor_caminho
        
resultado = dijkstra(grafo, "A", "F")

print("Menor caminho: ", resultado)