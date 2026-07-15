from dataclasses import dataclass


@dataclass
class BacktestSummary:

    draws_tested: int
    hits: list


class WalkForwardBacktester:

    def __init__(self):

        self.hits = []

    def add_result(self, hit):

        self.hits.append(hit)

    def summary(self):

        return BacktestSummary(
            draws_tested=len(self.hits),
            hits=self.hits,
        )