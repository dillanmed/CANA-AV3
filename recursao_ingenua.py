def mochila_recursiva(itens, n, capacidade):
    # Caso base: sem itens ou sem capacidade
    if n == 0 or capacidade == 0:
        return 0, []

    item = itens[n - 1]

    # Se o item não cabe, ignora ele
    if item["peso"] > capacidade:
        return mochila_recursiva(itens, n - 1, capacidade)

    # Opção 1: não levar o item
    valor_sem, itens_sem = mochila_recursiva(itens, n - 1, capacidade)

    # Opção 2: levar o item
    valor_com, itens_com = mochila_recursiva(
        itens,
        n - 1,
        capacidade - item["peso"]
    )

    valor_com += item["valor"]
    itens_com = itens_com + [item]

    # Escolhe a melhor opção
    if valor_com > valor_sem:
        return valor_com, itens_com
    else:
        return valor_sem, itens_sem