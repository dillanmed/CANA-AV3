# Problema: A Mochila do Explorador

## Parte 1: Análise do Problema
### Por que esse problema pode ser resolvido por Programação Dinâmica?

O problema pode ser resolvido por programação dinâmica pois ele apresenta duas caracteristicas fundamentais desse paradigma: subestrutura ótima e subproblemas sobrepostos.

A subestrutura ótima ocorre porque a melhor solução para a mochila depende das melhores soluções de capacidades menores. Por exemplo, para descobrir o melhor valor possível com capacidade 10, o algoritmo utiliza soluções ótimas já calculadas para capacidades menores, como 9, 8, 7 etc...

Os subproblemas sobrepostos acontecem porque várias combinações de itens fazem o algoritmo calcular repetidamente os mesmos estados, como analisar diversas vezes a melhor solução para uma determinada capacidade restante da mochila.

---

### Pilares de PD do Problema

| Pilar | Descrição | Exemplo Prático |
| :--- | :--- | :--- |
| **Subestrutura Ótima** | A solução ótima para o problema global contém soluções ótimas para os seus subproblemas. | Para descobrir o melhor valor possível para uma mochila de **capacidade 10**, o algoritmo utiliza as soluções ótimas já calculadas para capacidades menores (9, 8, 7, etc.). |
| **Subproblemas Sobrepostos** | O caminho para a solução exige calcular o mesmo subproblema várias vezes de forma redundante. | Diferentes combinações de itens fazem o algoritmo avaliar repetidamente os mesmos estados, como recalcular a melhor escolha para uma mesma capacidade restante. |


