import heapq
import joblib
import pandas as pd

from config import RF_MODEL

from core.history_context import HistoryContext
from core.feature_builder import build_features
from core.candidate_generator import generate_candidates


MODEL = joblib.load(RF_MODEL)


def ai_search(
    history,
    iterations=100000,
    top_k=5,
    batch_size=5000
):

    context = HistoryContext(history)

    best = []

    processed = 0

    while processed < iterations:

        current = min(batch_size, iterations - processed)

        tickets = generate_candidates(current)

        rows = [
            build_features(ticket, context)
            for ticket in tickets
        ]

        df = pd.DataFrame(rows)

        scores = MODEL.predict(df)

        for ticket, score in zip(tickets, scores):

            if len(best) < top_k:

                heapq.heappush(
                    best,
                    (score, ticket)
                )

            elif score > best[0][0]:

                heapq.heapreplace(
                    best,
                    (score, ticket)
                )

        processed += current

    best.sort(reverse=True)

    return [
        (ticket, score)
        for score, ticket in best
    ]