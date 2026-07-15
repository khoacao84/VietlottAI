from dataclasses import dataclass, field


@dataclass(slots=True)
class Experiment:
    """
    Mô tả một thí nghiệm.

    Mỗi experiment chỉ thay đổi đúng
    một yếu tố của hệ thống.
    """

    name: str

    description: str

    feature_flags: dict[str, bool] = field(
        default_factory=dict
    )

    model: str = "RandomForest"

    candidate_count: int = 100000