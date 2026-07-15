from domain.feature_vector import FeatureVector

from core.draw_features import (
    frequency,
    frequency_window,
    current_gap,
    average_gap,
    overdue_ratio,
)


def build_feature_vector(
    number,
    target,
    freq_all,
    freq10,
    freq30,
    gap,
    avg_gap,
    overdue,
):
    """
    Tạo FeatureVector từ các feature đã được tính sẵn.
    """

    return FeatureVector(
        frequency_all=freq_all.get(number, 0),
        frequency_last_10=freq10.get(number, 0),
        frequency_last_30=freq30.get(number, 0),
        current_gap=gap[number],
        target=target,
    )


def build_sample(history, next_draw):
    """
    Sinh 55 FeatureVector từ một cửa sổ lịch sử.
    """

    # ===== Chỉ tính một lần =====

    freq_all = frequency(history)

    freq10 = frequency_window(history, 10)

    freq30 = frequency_window(history, 30)

    gap = current_gap(history)

    avg_gap = average_gap(history)

    overdue = overdue_ratio(history)

    # ===========================

    winning = set(next_draw["numbers"])

    sample = []

    for number in range(1, 56):

        sample.append(

            build_feature_vector(

                number=number,

                target=1 if number in winning else 0,

                freq_all=freq_all,

                freq10=freq10,

                freq30=freq30,

                gap=gap,

                avg_gap=avg_gap,

                overdue=overdue,

            )

        )

    return sample


def build_dataset(
    draws,
    history_window=100,
):
    """
    Sinh toàn bộ dataset.

    Returns
    -------
    list[FeatureVector]
    """

    dataset = []

    total = len(draws)

    for start in range(total - history_window):

        history = draws[
            start:start + history_window
        ]

        next_draw = draws[
            start + history_window
        ]

        dataset.extend(

            build_sample(
                history,
                next_draw
            )

        )

    return dataset