from dataclasses import dataclass


@dataclass(slots=True)
class FeatureVector:
    """
    Một mẫu huấn luyện cho Machine Learning.

    Mỗi FeatureVector đại diện cho một số (1-55)
    tại một thời điểm trong lịch sử.
    """


    frequency_all: int

    frequency_last_10: int

    frequency_last_30: int

    current_gap: int

    target: int