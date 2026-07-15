from core.feature_builder import build_features


def build_row(
    ticket,
    context,
    matches
):

    row = build_features(
    ticket,
    context
    )

    row["matches"] = matches

    return row