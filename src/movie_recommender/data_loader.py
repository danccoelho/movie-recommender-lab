from pathlib import Path

import pandas as pd


class MovieLensDataLoader:
    def __init__(self, movies_path: str, ratings_path: str):
        self.movies_path = Path(movies_path)
        self.ratings_path = Path(ratings_path)


    def load(self) -> tuple[pd.DataFrame, pd.DataFrame]:
        self._validate_files()

        movies = pd.read_csv(self.movies_path)
        ratings = pd.read_csv(self.ratings_path)

        movies = (
            movies.drop_duplicates(subset=["movieId"])
            .reset_index(drop=True)
        )

        ratings = (
            ratings.drop_duplicates(
                subset=["userId", "movieId"],
                keep="last",
            )
            .reset_index(drop=True)
        )

        return movies, ratings


    def _validate_files(self) -> None:
        if not self.movies_path.exists():
            raise FileNotFoundError(
                f"Arquivo não encontrado: {self.movies_path}"
            )

        if not self.ratings_path.exists():
            raise FileNotFoundError(
                f"Arquivo não encontrado: {self.ratings_path}"
            )
        