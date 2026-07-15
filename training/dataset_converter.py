from dataclasses import asdict

import pandas as pd


def feature_vectors_to_dataframe(features):
    """
    Chuyển list[FeatureVector]
    thành pandas DataFrame.
    """

    rows = [
        asdict(feature)
        for feature in features
    ]

    return pd.DataFrame(rows)


def dataframe_to_xy(df):
    """
    Tách DataFrame thành X và y.
    """

    X = df.drop(
        columns=["target"]
    )

    y = df["target"]

    return X, y


def convert(features):
    """
    Trả về:

        X
        y
        dataframe
    """

    df = feature_vectors_to_dataframe(
        features
    )

    X, y = dataframe_to_xy(df)

    return X, y, df