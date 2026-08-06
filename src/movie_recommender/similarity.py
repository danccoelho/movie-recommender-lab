import pandas as pd

from sklearn.metrics.pairwise import cosine_similarity


class SimilarityRecommender:
    def __init__(self):
        self.movies: pd.DataFrame | None = None
        self.similarity_matrix: pd.DataFrame | None = None

    def fit(
        self,
        movies: pd.DataFrame,
        ratings: pd.DataFrame,
    ) -> None:
        self.movies = movies.copy()

        movie_user_matrix = ratings.pivot_table(
            index="movieId",
            columns="userId",
            values="rating",
            fill_value=0,
        )

        similarity = cosine_similarity(
            movie_user_matrix
        )

        self.similarity_matrix = pd.DataFrame(
            similarity,
            index=movie_user_matrix.index,
            columns=movie_user_matrix.index,
        )

    def recommend(
        self,
        movie_id: int,
        top_n: int = 10,
    ) -> pd.DataFrame:
        
        if self.similarity_matrix is None:
            raise RuntimeError(
                "Execute fit() antes de recommend()."
            )

        if movie_id not in self.similarity_matrix.index:
            raise ValueError(
                f"movieId={movie_id} não encontrado."
            )

        reference_movie = self.movies.loc[
            self.movies["movieId"] == movie_id
            ].iloc[0]

        print(f"\nFilme de referência -> {reference_movie['title']}")
        print(f"Gêneros: {reference_movie['genres']}")
        print()

        similar_movies = (
            self.similarity_matrix[movie_id]
            .sort_values(ascending=False)
            .drop(movie_id)
            .head(top_n)
            .rename("similarity")
            .reset_index()
        )

        result = similar_movies.merge(
            self.movies,
            on="movieId",
            how="left",
        )

        return result[
            [
                "movieId",
                "title",
                "genres",
                "similarity",
            ]
        ]