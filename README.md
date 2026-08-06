# 🎬 Movie Recommender Lab

Projeto desenvolvido para estudo e implementação de **Sistemas de Recomendação**, utilizando a base de dados **MovieLens**.

O objetivo é evoluir o projeto de forma incremental, implementando diferentes algoritmos de recomendação enquanto aplica boas práticas de desenvolvimento em Python, arquitetura de software e Machine Learning.

---

## 📚 Funcionalidades

Atualmente o projeto implementa:

- 📥 Carregamento e preparação básica da base MovieLens;
- ⭐ Sistema de recomendação **Best Seller**, baseado na média das avaliações e em uma quantidade mínima de avaliações.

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
│       └── best_seller.py
│
├── .gitignore
├── main.py
├── pyproject.toml
└── README.md
```

---

## 🛠️ Tecnologias

- Python 3.10+
- Pandas
- Scikit-Learn

---

# 🚀 Como executar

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

### Windows (PowerShell)

```bash
.venv\Scripts\Activate.ps1
```

### Windows (CMD)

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

---

## 5. Adicione a base MovieLens

Coloque os arquivos abaixo em:

```text
data/raw/
```

```text
movies.csv
ratings.csv
```

---

## 6. Execute o projeto

```bash
python main.py
```

---

# 🏗️ Arquitetura Atual

O fluxo da primeira versão é representado abaixo:

```text
movies.csv + ratings.csv
            │
            ▼
   MovieLensDataLoader
            │
            ▼
     movies + ratings
            │
            ▼
 BestSellerRecommender
            │
            ▼
     Top N recomendações
```

---

# 🗺️ Roadmap

## ✅ v0.1

- [x] Estrutura inicial do projeto
- [x] MovieLensDataLoader
- [x] Best Seller

## 🚧 Próximas versões

### v0.2

- [ ] Busca de filmes
- [ ] Similaridade entre filmes
