def mochila_bottom_up(itens, capacidade):
    n = len(itens)

    # Cria tabela com n+1 linhas e capacidade+1 colunas
    dp = [[0 for _ in range(capacidade + 1)] for _ in range(n + 1)]

    # Preenche a tabela
    for i in range(1, n + 1):
        peso = itens[i - 1]["peso"]
        valor = itens[i - 1]["valor"]

        for w in range(1, capacidade + 1):
            if peso > w:
                dp[i][w] = dp[i - 1][w]
            else:
                dp[i][w] = max(
                    dp[i - 1][w],
                    valor + dp[i - 1][w - peso]
                )

    # Recupera os itens escolhidos
    itens_escolhidos = []
    w = capacidade

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            item = itens[i - 1]
            itens_escolhidos.append(item)
            w -= item["peso"]

    return dp[n][capacidade], itens_escolhidos