from dataclasses import dataclass
from datetime import date


@dataclass(slots=True)
class Draw:

    draw_id: int

    draw_date: date

    numbers: list[int]

    special: int