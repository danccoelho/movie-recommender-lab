# 🎬 Movie Recommender Lab

Projeto desenvolvido para estudo e implementação de **Sistemas de Recomendação**, utilizando a base de dados **MovieLens**.

O objetivo é evoluir o projeto de forma incremental, implementando diferentes estratégias de recomendação e aplicando boas práticas de desenvolvimento em Python, arquitetura de software e Machine Learning.

---

## 📚 Funcionalidades

Atualmente, o projeto implementa:

* 📥 Carregamento e preparação básica dos dados do MovieLens;
* ⭐ Sistema de recomendação **Best Seller**;
* 🔎 Sistema de recomendação baseado em **similaridade entre filmes**.

---

## 📁 Estrutura do Projeto

```text
movie-recommender-lab/
│
├── data/
│   └── raw/
│       ├── movies.csv
│       └── ratings.csv
│
├── src/
│   └── movie_recommender/
│       ├── __init__.py
│       ├── data_loader.py
│       ├── best_seller.py
│       └── similarity.py
│
├── .gitignore
├── main.py
├── pyproject.toml
└── README.md
```

---

## 🛠️ Tecnologias

* Python 3.10+
* Pandas
* Scikit-Learn

---

# 🧠 Sistemas de Recomendação

## ⭐ Best Seller

O modelo **Best Seller** recomenda os filmes com melhor avaliação, considerando:

* Média das notas;
* Quantidade mínima de avaliações.

As avaliações são agrupadas por `movieId`, gerando:

```text
rating_mean  → média das avaliações
rating_count → quantidade de avaliações
```

Somente filmes que atingem o valor definido em `minimum_ratings` entram no ranking:

```python
best_seller = BestSellerRecommender(
    minimum_ratings=50
)
```

Nesse exemplo, apenas filmes com pelo menos `50` avaliações são considerados.

Depois, os resultados são ordenados pela maior média e, em caso de empate, pela maior quantidade de avaliações.

```text
Avaliações
    ↓
Média e quantidade por filme
    ↓
Filtro mínimo de avaliações
    ↓
Ordenação
    ↓
Top N filmes
```

Exemplo:

```python
best_seller.fit(
    movies=movies,
    ratings=ratings,
)

recommendations = best_seller.recommend(
    top_n=10
)
```

---

## 🔎 Similaridade entre Filmes

O modelo utiliza **filtragem colaborativa baseada em itens**.

Filmes são considerados semelhantes quando recebem padrões de avaliações parecidos dos mesmos usuários. Informações como gênero, diretor ou sinopse não são utilizadas no cálculo.

As avaliações são transformadas em uma matriz filme × usuário:

```text
            Usuário 1   Usuário 2   Usuário 3
Filme A         5.0         4.0         0.0
Filme B         4.5         4.0         0.0
Filme C         1.0         0.0         5.0
```

O valor `0` indica que o usuário não avaliou o filme.

Em seguida, a **similaridade cosseno** compara os padrões de avaliação:

```python
cosine_similarity(movie_user_matrix)
```

Quanto mais próximo de `1`, maior a similaridade entre os filmes.

```text
Avaliações
    ↓
Matriz filme × usuário
    ↓
Similaridade cosseno
    ↓
Ordenação por similaridade
    ↓
Top N filmes semelhantes
```

Exemplo:

```python
similarity.fit(
    movies=movies,
    ratings=ratings,
)

reference_movie, recommendations = similarity.recommend(
    movie_id=1,
    top_n=10,
)
```

Parâmetros:

```text
movie_id → filme usado como referência
top_n    → quantidade de recomendações
```

O próprio filme de referência é removido da lista final, pois sua similaridade com ele mesmo é igual a `1`.


---

# 🏗️ Arquitetura Atual

O fluxo atual do projeto é:

```text
movies.csv + ratings.csv
            │
            ▼
   MovieLensDataLoader
            │
            ▼
     movies + ratings
            │
            ├───────────────────────┐
            │                       │
            ▼                       ▼
 BestSellerRecommender    SimilarityRecommender
            │                       │
            ▼                       ▼
Ranking de filmes       Filmes semelhantes
            │                       │
            └───────────┬───────────┘
                        ▼
               Top N recomendações
```

O `MovieLensDataLoader` é responsável por:

* Carregar os arquivos CSV;
* Verificar se os arquivos existem;
* Remover filmes duplicados;
* Remover avaliações duplicadas;
* Retornar os DataFrames preparados.

Os recomendadores recebem os DataFrames preparados e executam suas respectivas estratégias.

---

# 🚀 Como Executar

## 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/movie-recommender-lab.git

cd movie-recommender-lab
```

## 2. Crie um ambiente virtual

### Windows

```bash
python -m venv .venv
```

### Linux / macOS

```bash
python3 -m venv .venv
```

---

## 3. Ative o ambiente virtual

### Windows — PowerShell

```bash
.venv\Scripts\Activate.ps1
```

### Windows — CMD

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

---

## 4. Instale o projeto

```bash
pip install -e .
```

Esse comando instala as dependências definidas no `pyproject.toml` e registra o projeto em modo editável.

---

## 5. Adicione a base MovieLens

Coloque os arquivos abaixo dentro da pasta:

```text
data/raw/
```

A estrutura deve ficar assim:

```text
data/
└── raw/
    ├── movies.csv
    └── ratings.csv
```

---

## 6. Execute o projeto

```bash
python main.py
```

---

# 🗺️ Roadmap

## ✅ v0.1

* [x] Estrutura inicial do projeto;
* [x] MovieLensDataLoader;
* [x] Sistema de recomendação Best Seller.

## ✅ v0.2

* [x] Sistema de recomendação por similaridade;
* [x] Similaridade cosseno entre filmes;
* [x] Retorno do filme utilizado como referência.

## 🚧 Próximas versões

* []
* []
* []
