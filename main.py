from dados import itens, capacidades
from recursao_ingenua import mochila_recursiva
from top_down_memoizacao import mochila_top_down
from bottom_up_tabulacao import mochila_bottom_up


def imprimir_resultado(nome_versao, valor, itens_escolhidos):
    peso_total = sum(item["peso"] for item in itens_escolhidos)

    print(f"\n{nome_versao}")
    print(f"Valor ótimo: {valor}")
    print(f"Peso total: {peso_total}")
    print("Itens escolhidos:")

    for item in itens_escolhidos:
        print(f"- {item['nome']} | Peso: {item['peso']} | Valor: {item['valor']}")


for capacidade in capacidades:
    print("=" * 50)
    print(f"Capacidade da mochila: {capacidade}")

    valor_a, itens_a = mochila_recursiva(itens, len(itens), capacidade)
    imprimir_resultado("Versão A - Recursão Ingênua", valor_a, itens_a)

    valor_b, itens_b = mochila_top_down(itens, len(itens), capacidade)
    imprimir_resultado("Versão B - Top-down com Memoização", valor_b, itens_b)

    valor_c, itens_c = mochila_bottom_up(itens, capacidade)
    imprimir_resultado("Versão C - Bottom-up com Tabulação", valor_c, itens_c)