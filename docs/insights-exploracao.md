# Insights da exploração

Resultados do notebook [`notebooks/exploracao.ipynb`](../notebooks/exploracao.ipynb), etapa **Entendimento dos Dados** do CRISP-DM.
Base analisada: `data/raw/games.csv`, com **125.855 jogos** e **40 colunas**.

Este documento registra o que foi aprendido. As correções ficam para o notebook de limpeza.

---

## 1. O arquivo tem um defeito de estrutura

- O cabeçalho tem **39 nomes**, mas cada linha tem **40 campos**.
- As colunas `Discount` e `DLC count` vieram juntas em um único nome: `DiscountDLC count`.
- Se o CSV for lido do jeito normal, **todas as colunas depois dessa ficam deslocadas** e os valores vão parar na coluna errada.
- **Aprendizado:** antes de analisar qualquer valor, confira se o número de nomes no cabeçalho bate com o número de campos das linhas.

## 2. Duplicatas

| Verificação | Resultado |
|---|---|
| Linhas idênticas | 0 |
| `AppID` repetido | 0 |
| Linhas com `Name` repetido | 2.218 |
| Linhas com `Name` + `Release date` repetidos | 181 |

- `AppID` é uma chave única confiável.
- Os nomes repetidos são, na maioria, jogos diferentes com o mesmo nome ("Escape", "Loop") ou várias edições do mesmo jogo (por exemplo, "Shadow of the Tomb Raider: Definitive Edition" aparece 20 vezes).
- **Aprendizado:** não deduplicar por nome. Usar `AppID`.

## 3. Valores nulos

### Nulos explícitos (`NaN`)

| Coluna | % nulos |
|---|---|
| `Movies` | 100,00% |
| `Score rank` | 99,97% |
| `Metacritic url` | 96,62% |
| `Reviews` | 90,32% |
| `Notes` | 81,48% |
| `Website` | 59,86% |
| `Support url` | 56,06% |
| `Tags` | 33,77% |
| `Support email` | 17,98% |
| `Categories`, `Publishers`, `About the game`, `Developers`, `Genres` | ~7% |
| `Screenshots` | 4,79% |
| `Name` | 1 linha |

### Nulos "disfarçados"

Muitos valores ausentes não aparecem como `NaN`:

| Forma | Onde | Quantidade |
|---|---|---|
| Lista vazia `[]` | `Full audio languages` | 74.622 (59%) |
| Lista vazia `[]` | `Supported languages` | 8.391 (7%) |
| Zero = "sem nota" | `User score` | 99,97% |
| Zero = "sem nota" | `Metacritic score` | 96,62% |
| Faixa `0 - 0` | `Estimated owners` | 24.579 (19,5%) |

- **Aprendizado:** contar só `isna()` esconde boa parte dos ausentes. É preciso olhar também texto vazio, `[]` e zeros que significam "sem informação".
- `Movies` e `Score rank` não têm informação útil. `User score` e `Metacritic score` estão vazios em quase todos os jogos e servem pouco como variável.

## 4. Tipos e formatos

- `Release date` é texto, mas todas as datas usam o mesmo formato (`Mmm D, AAAA`) e todas convertem sem erro. Vão de **1997-06-30 a 2026-12-01**.
- `Estimated owners` é uma **faixa em texto** (`"0 - 20000"`), não um número. Tem 14 faixas.
- `Supported languages` e `Full audio languages` são **listas Python guardadas como texto** (`"['English', 'French']"`).
- `Genres`, `Categories`, `Tags`, `Developers` e `Publishers` guardam **vários valores separados por vírgula**.
- **Aprendizado:** essas colunas precisam ser convertidas (datetime, mínimo/máximo da faixa, listas) antes de virar variáveis.

## 5. Distribuições e outliers

Quase todas as colunas numéricas têm **muitos zeros e uma cauda longa à direita**:

| Coluna | % de zeros | Máximo |
|---|---|---|
| `Average playtime forever` | 79,2% | 3.429.544 min (~6,5 anos) |
| `Peak CCU` | 84,4% | 1.013.936 |
| `Recommendations` | 83,3% | 4.830.455 |
| `DLC count` | 85,7% | 3.703 |
| `Positive` | 36,2% | 7.642.084 |
| `Negative` | 46,4% | 1.173.003 |
| `Price` | 21,2% (gratuitos) | US$ 999,98 |

- **Preço:** mediana de US$ 2,39; 95% dos jogos custam até US$ 14,99 e 99% até US$ 29,99. Apenas 7 jogos passam de US$ 200.
- **Aprendizado sobre o método IQR:** com tantos zeros, o IQR fica igual a 0 e **qualquer valor diferente de zero vira outlier**. Os limites só fazem sentido quando calculados entre os valores maiores que zero (ex.: limite de `Price` ≈ US$ 15,24; `Peak CCU` ≈ 36).
- O z-score robusto (mediana e MAD) é mais confiável do que o z-score comum, que é puxado pelos próprios extremos.
- Os valores extremos são, em geral, **jogos reais muito populares** e não erros. Por isso a melhor opção é transformar (ex.: log) em vez de remover.

## 6. Anomalias de regra de negócio

| Regra | Linhas | % |
|---|---|---|
| Sem nenhuma review (`Positive + Negative = 0`) | 42.899 | 34,1% |
| Playtime mediano maior que o médio | 9.807 | 7,8% |
| Sem desenvolvedor | 8.449 | 6,7% |
| Nome parece demo / playtest / beta / test | 8.424 | 6,7% |
| Sem gêneros | 8.423 | 6,7% |
| `Recommendations > 0` mas sem reviews | 2.494 | 2,0% |
| Playtime das últimas 2 semanas maior que o total | 367 | 0,3% |
| Preço acima de US$ 200 | 7 | ~0% |
| Desconto de 100% em jogo pago | 2 | ~0% |
| Nome ausente | 1 | ~0% |

Verificações **sem nenhum problema**: preço negativo, desconto fora de 0–100, idade mínima fora de 0–21, notas fora de 0–100, data no futuro, jogo sem plataforma, `AppID` inválido, owners `0 - 0` com reviews ou com jogadores simultâneos.

- **Aprendizado:** um terço do catálogo não tem nenhuma review, então não é possível medir o sucesso desses jogos. O alvo (`positive_ratio`) só pode ser calculado para quem tem reviews. Há **56.662 jogos com 10 ou mais reviews** e **30.624 com 50 ou mais**.
- Entre os jogos com 10 ou mais reviews, a proporção de reviews positivas tem mediana de **81%** e média de **77%**. O alvo é concentrado em valores altos, o que deve ser levado em conta ao definir o que é "bem avaliado".
- Demos, playtests e betas são produtos diferentes de um jogo lançado e podem distorcer a análise.

## 7. Variáveis categóricas

| Coluna | Valores distintos | Ausentes |
|---|---|---|
| `Genres` | 33 | 8.423 |
| `Categories` | 58 | 8.966 |
| `Tags` | 452 | 42.502 |
| `Developers` | 77.575 | 8.449 |
| `Publishers` | 64.584 | 8.922 |

- Gêneros mais comuns: Indie (82.884), Casual (51.677), Action (47.344), Adventure (46.293).
- `Genres` mistura gêneros de jogo com tipos de software (Utilities, Video Production, Accounting) e com classificações de conteúdo (Violent, Gore, Nudity).
- **692 desenvolvedores** aparecem com mais de uma grafia (ex.: `1UP Games` e `1UP games`).
- `Developers` e `Publishers` têm cardinalidade muito alta para one-hot. `Genres` e `Categories` funcionam bem como colunas binárias.
- Plataformas: Windows 99,97%, Mac 17,3%, Linux 12,8%. `Windows` quase não varia e quase não traz informação.
- Idiomas suportados: mediana de 1 idioma por jogo, máximo de 103.

## 8. Linha do tempo

O catálogo cresce rápido: 2.515 lançamentos em 2015, 8.804 em 2020 e 24.973 em 2025.
Jogos recentes tiveram menos tempo para acumular reviews e donos, então **o ano de lançamento interfere no sucesso medido**.

## 9. Cuidado com data leakage

Várias colunas só existem **depois** do lançamento e não podem ser variáveis de entrada de um modelo que prevê o sucesso antes do lançamento:

`Estimated owners`, `Peak CCU`, `Positive`, `Negative`, `Recommendations`, todas as colunas de playtime, `Metacritic score`, `User score`, `Score rank` e `Reviews`.

---

## Lista de tarefas para a limpeza

1. Ler o CSV com os nomes de colunas corrigidos (`Discount` e `DLC count` separados).
2. Remover colunas sem informação: `Movies`, `Score rank`; avaliar `User score` e `Metacritic score`.
3. Padronizar ausentes: `[]` e texto vazio para `NaN`; zeros que significam "sem nota" para `NaN`.
4. Converter `Release date` para datetime.
5. Separar `Estimated owners` em mínimo e máximo numéricos.
6. Transformar idiomas, gêneros, categorias e tags em listas.
7. Decidir o que fazer com demos, playtests e betas.
8. Filtrar jogos com reviews suficientes para calcular o alvo (por exemplo, 10 ou mais).
9. Tratar caudas longas com transformação log em vez de remover os valores.
10. Padronizar grafia de desenvolvedores e publicadoras.
11. Investigar inconsistências de playtime e `Recommendations > 0` sem reviews.
12. Separar as colunas pós-lançamento para não vazarem para o modelo.
