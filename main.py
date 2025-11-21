def max_score_no_dp(A):
    # Função recursiva para calcular a pontuação máxima que o primeiro jogador pode obter
    repeated_plays = {}
    def play(i, j):
        # Se restar apenas um elemento, o jogador pega esse valor
        if i == j:
            return A[i]
        
        # As jogadas são memorizadas, para recuperação do resultado caso sejam repetidas
        if (i, j) in repeated_plays.keys():
            return  repeated_plays[(i, j)]

        # A pontuação é calculada somando o elemento atual, com a soma de todo o vetor
        # substraindo a pontuação ótima do adversário

        # O jogador pega o primeiro elemento A[i]
        pick_first = A[i] + sum(A[i+1:j+1]) - play(i+1, j) if i+1 <= j else A[i]
        
        # Caso 2: O jogador pega o último elemento A[j]
        pick_last = A[j] + sum(A[i:j]) - play(i, j-1) if i <= j-1 else A[j]
        
        # O jogador escolhe a melhor das duas opções
        result = max(pick_first, pick_last)

        # Resultado é memorizado
        repeated_plays[(i, j)] = result
        return result
    
    # Chama a função recursiva para o intervalo completo
    
    return play(0, len(A)-1)

# Testando a função
A = [4, 5, 1, 3]
print(max_score_no_dp(A))  # A saída será a pontuação máxima do primeiro jogador
    