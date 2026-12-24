import pandas as pd

from src.preprocessing import FEATURES, TARGET, build_model, clean_data
from src.make_dataset import make_dataset


def test_make_dataset():
    df = make_dataset(n=300, seed=0)

    assert len(df) == 300
    assert TARGET in df.columns
    assert all(col in df.columns for col in FEATURES)


def test_clean_data():
    df = make_dataset(n=100, seed=0)
    df.loc[0, "age"] = None

    cleaned = clean_data(df)

    assert cleaned["age"].isna().sum() == 0


def test_build_model(small_model):
    df = make_dataset(n=20, seed=1)

    predictions = small_model.predict(df[FEATURES])

    assert len(predictions) == 20
    assert set(predictions).issubset({0, 1})
