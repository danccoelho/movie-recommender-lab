from movie_recommender.best_seller import BestSellerRecommender
from movie_recommender.data_loader import MovieLensDataLoader
from movie_recommender.similarity import SimilarityRecommender


def main() -> None:

    # Carrega os dados
    loader = MovieLensDataLoader(
        movies_path="data/raw/movies.csv",
        ratings_path="data/raw/ratings.csv",
    )

    movies, ratings = loader.load()

    print()
    print("=" * 50  + " Base carregada com sucesso " + "=" * 39)
    print(f"Filmes: {len(movies)}")
    print(f"Avaliações: {len(ratings)}")
    print(f"Usuários: {ratings['userId'].nunique()}")

    # Best Seller
    print("\n" + "=" * 50 + " BEST SELLER " + "=" * 54)

    best_seller = BestSellerRecommender(
        minimum_ratings=50
    )

    best_seller.fit(
        movies=movies,
        ratings=ratings,
    )

    print(best_seller.recommend(top_n=10))

    # Similaridade
    print()
    print("=" * 54  + " FILMES SIMILARES " + "=" * 50)
    
    similarity = SimilarityRecommender()

    similarity.fit(
        movies=movies,
        ratings=ratings,
    )

    print(
        similarity.recommend(
            movie_id=1,
            top_n=10,
        )
    )


if __name__ == "__main__":
    main()