from core.pair import calculate_pairs
from core.stats import number_frequency
from core.temporal_features import build_last_seen


class HistoryContext:

    def __init__(self, history):

        numbers = [
            d["numbers"]
            for d in history
        ]

        self.draw_count = len(numbers)

        self.number_set = set()

        for draw in numbers:
            self.number_set.update(draw)

        self.frequency = number_frequency(
            numbers
        )

        self.pair_counter = calculate_pairs(
            numbers
        )

        self.last_seen = build_last_seen(
            numbers
        )