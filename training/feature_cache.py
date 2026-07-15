from core.draw_features import (
    frequency,
    frequency_window,
    current_gap,
    hot_numbers,
    cold_numbers,
)


class FeatureCache:
    """
    Cache toàn bộ feature được tính từ lịch sử quay số.

    Mỗi feature chỉ được tính đúng một lần.
    """

    def __init__(self, draws):

        self.draws = draws

        print("Building Feature Cache...")

        self.frequency_all = frequency(draws)

        self.frequency_10 = frequency_window(
            draws,
            10
        )

        self.frequency_30 = frequency_window(
            draws,
            30
        )

        self.current_gap = current_gap(draws)

        self.hot = dict(
            hot_numbers(draws, 30)
        )

        self.cold = dict(
            cold_numbers(draws, 30)
        )

        print("Feature Cache Ready.")

    def feature_vector(self, number):

        return {

            "number": number,

            "frequency_all":
                self.frequency_all.get(number, 0),

            "frequency_last_10":
                self.frequency_10.get(number, 0),

            "frequency_last_30":
                self.frequency_30.get(number, 0),

            "current_gap":
                self.current_gap[number],

            "hot_score":
                self.hot.get(number, 0),

            "cold_score":
                self.cold.get(number, 0)

        }