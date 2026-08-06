import pandas as pd


class BestSellerRecommender:
    def __init__(self, minimum_ratings: int = 50):
        self.minimum_ratings = minimum_ratings
        self.ranking: pd.DataFrame | None = None


    def fit(
        self,
        movies: pd.DataFrame,
        ratings: pd.DataFrame,
    ) -> None:
        rating_summary = (
            ratings.groupby("movieId")
            .agg(
                rating_mean=("rating", "mean"),
                rating_count=("rating", "count"),
            )
            .reset_index()
        )

        ranking = movies.merge(
            rating_summary,
            on="movieId",
            how="inner",
        )

        ranking = ranking[
            ranking["rating_count"] >= self.minimum_ratings
        ]

        self.ranking = ranking.sort_values(
            by=["rating_mean", "rating_count"],
            ascending=[False, False],
        ).reset_index(drop=True)


    def recommend(self, top_n: int = 10) -> pd.DataFrame:
        if self.ranking is None:
            raise RuntimeError(
                "Execute fit() antes de recommend()."
            )

        return self.ranking.head(top_n)
    