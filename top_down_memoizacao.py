def mochila_top_down(itens, n, capacidade, memo=None):
    if memo is None:
        memo = {}

    # Caso base
    if n == 0 or capacidade == 0:
        return 0, []

    # Verifica se já foi calculado
    chave = (n, capacidade)
    if chave in memo:
        return memo[chave]

    item = itens[n - 1]

    if item["peso"] > capacidade:
        resultado = mochila_top_down(itens, n - 1, capacidade, memo)
    else:
        valor_sem, itens_sem = mochila_top_down(itens, n - 1, capacidade, memo)

        valor_com, itens_com = mochila_top_down(
            itens,
            n - 1,
            capacidade - item["peso"],
            memo
        )

        valor_com += item["valor"]
        itens_com = itens_com + [item]

        if valor_com > valor_sem:
            resultado = (valor_com, itens_com)
        else:
            resultado = (valor_sem, itens_sem)

    # Guarda o resultado
    memo[chave] = resultado
    return resultado