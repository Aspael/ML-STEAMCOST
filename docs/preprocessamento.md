# Pré-processamento dos dados

Resultados dos notebooks [`notebooks/preprocessamento.ipynb`](../notebooks/preprocessamento.ipynb) (seções 1 a 6 e 8 deste documento) e [`notebooks/feature_engineering.ipynb`](../notebooks/feature_engineering.ipynb) (seções 7 e 9), etapa **Preparação dos Dados** do CRISP-DM.
Entrada: `data/raw/games.csv` (**125.855 jogos**, 40 colunas).
Saída: `data/processed/games_features.csv`, com a base pronta para o modelo (**55.769 jogos**, **145 variáveis** e o alvo).

Fluxo: `preprocessamento.ipynb` → `feature_engineering.ipynb` → `divisao_treino_teste.ipynb`.

Este documento explica o que foi feito em cada passo e por quê. Os problemas tratados aqui foram levantados em [`insights-exploracao.md`](insights-exploracao.md).

---

## Arquivos gerados

| Arquivo | Linhas × colunas | Conteúdo |
|---|---|---|
| `data/processed/games_limpo.csv` | 125.855 × 39 | Catálogo inteiro limpo e com os tipos certos, **antes dos filtros**. Inclui colunas pós-lançamento. Serve para análises e para o assistente LangChain. As listas são gravadas separadas por `\|`. |
| `data/interim/games_preprocessado.csv` | 55.769 × 42 | Gerado por `preprocessamento.ipynb`: jogos que passaram nos filtros, limpos e com o alvo. As listas são gravadas em JSON. É a entrada de `feature_engineering.ipynb`. |
| `data/interim/games_preprocessado_meta.json` | — | Colunas de lista, parâmetros e filtros aplicados no pré-processamento. |
| `data/processed/games_features.csv` | 55.769 × 149 | Gerado por `feature_engineering.ipynb`. Base **pronta para o modelo**: 2 identificadores, 145 variáveis de entrada e 2 alvos. Tudo numérico, sem nulos. É a entrada de `divisao_treino_teste.ipynb`. |
| `data/processed/games_features_meta.json` | — | Diz quais colunas são identificadores, variáveis e alvos, além dos parâmetros e dos filtros aplicados. |

Como carregar (é o que `divisao_treino_teste.ipynb` faz):

```python
meta = json.loads(Path("../data/processed/games_features_meta.json").read_text(encoding="utf-8"))
base = pd.read_csv(Path("../data/processed") / meta["arquivo"])

X = base[meta["features"]]
y = base[meta["alvo_classificacao"]]   # ou meta["alvo_regressao"]
```

## Parâmetros

Ficam na primeira célula de cada notebook, para facilitar novos ciclos do CRISP-DM: `MIN_REVIEWS` e `LIMIAR_ALVO` em `preprocessamento.ipynb`; `MIN_FREQ_FLAG`, `TOP_TAGS` e `USAR_TAGS` em `feature_engineering.ipynb`.

| Parâmetro | Valor | O que controla |
|---|---|---|
| `MIN_REVIEWS` | 10 | Mínimo de reviews (`positive + negative`) para o alvo ser confiável |
| `LIMIAR_ALVO` | 0,80 | `positive_ratio` a partir do qual o jogo é "bem avaliado" |
| `MIN_FREQ_FLAG` | 100 | Um gênero, categoria ou tag precisa aparecer em pelo menos 100 jogos para virar coluna |
| `TOP_TAGS` | 50 | Quantas tags mais comuns viram colunas |
| `USAR_TAGS` | `True` | Liga ou desliga as variáveis de tags (ver [Cuidado com data leakage](#7-cuidado-com-data-leakage)) |

---

## 1. Estrutura e nomes

- O cabeçalho tem 39 nomes e as linhas têm 40 campos. A leitura usa os nomes corrigidos, com `Discount` e `DLC count` separados.
- Os nomes das colunas viram `snake_case` (`Release date` → `release_date`, `AppID` → `app_id`).
- O notebook confere que há 40 colunas e que `app_id` é único.

## 2. Colunas removidas

| Coluna | Motivo |
|---|---|
| `movies` | 100% nula |
| `score_rank` | 99,97% nula |
| `user_score` | 99,97% zero, que significa "sem nota" |
| `metacritic_url` | Só um link. A nota fica em `metacritic_score`. |
| `reviews` | Texto livre de críticas, 90% nulo e pós-lançamento |
| `header_image` | Link de imagem |
| `notes` | Texto livre (81% nulo). Fica só o indicador `tem_notes`. |
| `screenshots`, `website`, `support_url`, `support_email` | Links. Viram `n_screenshots`, `tem_website`, `tem_support_url` e `tem_support_email`. |

## 3. Valores ausentes

| Caso | Tratamento | Quantidade |
|---|---|---|
| Texto vazio ou `[]` | Vira `NaN` | 83.013 células |
| `metacritic_score = 0` | Vira `NaN` (sem nota) | 96,6% dos jogos |
| `estimated_owners = "0 - 0"` | `owners_min` e `owners_max` viram `NaN` | 24.579 jogos |
| `price = 0` | **Fica como está**: é jogo gratuito, não valor ausente | — |

## 4. Tipos e formatos

- **`release_date`** vira `datetime`. Nenhuma data ficou inválida. O intervalo vai de 1997-06-30 a 2026-12-01.
- **`estimated_owners`** vira duas colunas numéricas: `owners_min` e `owners_max`.
- **Idiomas** (`supported_languages`, `full_audio_languages`): o texto `"['English', 'French']"` vira uma lista de verdade. A limpeza tira restos de HTML e BBCode (`English[b][/b]`, `German;`, `&amp;lt;strong&amp;gt;`) e remove repetidos.
- **`genres`, `categories`, `tags`**: o texto separado por vírgula vira lista, sem repetidos.

## 5. Desenvolvedores e publicadoras

Dois problemas:

1. **A vírgula aparece dentro do nome.** Em `"Accolade, Inc."`, separar por vírgula criava uma empresa falsa chamada `Inc.`. Agora, quando o pedaço é só um sufixo de empresa (`Inc.`, `LLC`, `Ltd.`, `GmbH`...), ele volta a ser colado ao nome anterior.
   - `"TAITO CORP.,M2 Co., Ltd."` → `["TAITO CORP.", "M2 Co., Ltd."]`
2. **A mesma empresa aparece com grafias diferentes.** Cada empresa ganha uma **chave normalizada**: minúsculas, sem pontuação e sem sufixo societário. Assim `1UP Games` e `1UP games` passam a ser a mesma empresa. **1.268 chaves** juntaram grafias diferentes.

As colunas `developer_chave` e `publisher_chave` guardam a chave da primeira empresa da lista.

## 6. Filtros

Os filtros são aplicados em ordem, e cada linha é contada só no primeiro filtro que a remove.

| Filtro | Removidos | Restantes | % do bruto |
|---|---|---|---|
| Nome ausente | 1 | 125.854 | 0,0% |
| Nome com `demo`, `playtest`, `beta`, `test`, `prologue`, `soundtrack` ou `ost` | 8.995 | 116.859 | 7,1% |
| Só gêneros de software (`Utilities`, `Video Production`, `Accounting`...) | 1.199 | 115.660 | 1,0% |
| Menos de 10 reviews | 59.891 | **55.769** | 47,6% |

- **Não deduplicamos por nome.** `app_id` é único, e nomes repetidos são jogos ou edições diferentes.
- Um jogo que tem um gênero de software **e** um gênero de jogo continua na base. Por isso ainda existem `genre_utilities` e `genre_design_illustration`.
- O filtro por nome procura palavras inteiras, mas pode remover algum jogo real que tenha "Test" ou "Beta" no título.
- **Valores extremos não são removidos.** Na exploração eles se mostraram jogos reais e populares. Em vez de removê-los, aplicamos `log1p`.

## 7. Cuidado com data leakage

O modelo precisa prever o sucesso **antes do lançamento**. Por isso, colunas que só existem depois do lançamento **não entram como variável**:

`owners_min`, `owners_max`, `peak_ccu`, `positive`, `negative`, `n_reviews`, `recommendations`, todas as colunas de playtime, `metacritic_score`, `discount` (promoção ativa no dia da coleta) e `dlc_count` (DLCs lançados ao longo do tempo).

Essas colunas continuam em `games_limpo.csv` para análises.

**Duas situações merecem atenção:**

- **Tags.** O desenvolvedor define as tags iniciais, mas a comunidade pode adicionar tags e votar nelas depois do lançamento. `n_tags` é a variável com maior correlação com o alvo (0,25), o que pode indicar justamente esse efeito: jogos com mais jogadores acumulam mais tags. Na modelagem, **compare o desempenho com `USAR_TAGS = True` e `False`**.
- **Experiência da empresa.** `dev_jogos_anteriores` e `pub_jogos_anteriores` contam só os lançamentos **anteriores** à data de cada jogo. A contagem usa o catálogo completo, antes dos filtros, para incluir jogos sem reviews. Jogos lançados no mesmo dia não contam como anteriores uns dos outros.

## 8. Alvo

| Alvo | Definição | Uso |
|---|---|---|
| `positive_ratio` | `positive / (positive + negative)` | Regressão |
| `bem_avaliado` | `1` se `positive_ratio >= 0,80`, senão `0` | Classificação (definição do README) |

`positive_ratio` tem média de 0,773 e mediana de 0,813. Com o limiar de 80%, as classes ficam **equilibradas**: 53,6% bem avaliados e 46,4% não.

## 9. Variáveis de entrada (145)

| Grupo | Variáveis | Observação |
|---|---|---|
| Preço | `price`, `log_price`, `is_free` | `log1p` por causa da cauda longa |
| Conteúdo | `required_age`, `log_achievements`, `tem_achievements` | |
| Lançamento | `release_year`, `release_month`, `release_dayofweek` | O ano também capta o efeito de jogos recentes terem menos tempo para acumular reviews |
| Plataformas | `mac`, `linux`, `n_plataformas` | `windows` fica de fora: 99,97% dos jogos rodam no Windows |
| Idiomas | `n_idiomas`, `log_n_idiomas`, `n_idiomas_audio`, `tem_ingles` | |
| Página da loja | `len_descricao` (log do tamanho), `n_screenshots`, `tem_website`, `tem_support_url`, `tem_support_email`, `tem_notes` | |
| Empresa | `sem_desenvolvedor`, `auto_publicado`, `n_desenvolvedores`, `log_dev_jogos_anteriores`, `log_pub_jogos_anteriores` | Substituem o one-hot de `developers` e `publishers`, que têm dezenas de milhares de valores |
| Contagens | `n_generos`, `n_categorias`, `n_tags` | |
| Gêneros | 16 colunas `genre_*` (0/1) | Só os que aparecem em pelo menos 100 jogos |
| Categorias | 49 colunas `cat_*` (0/1) | Só as que aparecem em pelo menos 100 jogos |
| Tags | 50 colunas `tag_*` (0/1) | As 50 mais comuns |

Antes de salvar, o notebook confere que não há colunas duplicadas nem constantes, que tudo é numérico e que não há nulos nem infinitos.

### Variáveis com maior correlação com `positive_ratio`

Correlação simples, só como checagem de que as variáveis fazem sentido. Não mede importância no modelo.

| Variável | Correlação |
|---|---|
| `n_tags` | 0,253 |
| `release_year` | 0,221 |
| `tag_2d` | 0,217 |
| `cat_steam_cloud` | 0,189 |
| `tag_singleplayer` | 0,189 |
| `log_achievements` | 0,182 |
| `tem_achievements` | 0,178 |
| `tag_cute` | 0,171 |
| `tag_pixel_graphics` | 0,167 |
| `cat_full_controller_support` | 0,167 |

---

## O que fica para a modelagem

1. **Divisão treino/teste** estratificada por `bem_avaliado`.
2. **`StandardScaler` dentro de um `Pipeline`**: a escala deve ser ajustada só no treino, para não vazar informação do teste. Por isso ela não foi aplicada aqui.
3. **Baseline** com Regressão Logística e comparação com Random Forest e Gradient Boosting.
4. **Teste com e sem tags** (`USAR_TAGS`), para medir quanto do desempenho vem delas.
5. Instalar o `scikit-learn` no `.venv`: está no `requirements.txt`, mas ainda não está instalado.
