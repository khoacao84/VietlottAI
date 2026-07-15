from core.features import (
    ticket_sum,
    odd_even,
    low_high,
    consecutive_count
)

from core.temporal_features import (
    average_gap,
    max_gap,
    min_gap
)

from core.coverage import (
    weighted_coverage_score
)

from core.advanced_features import (
    hot_score,
    cold_score,
    prime_count,
    fibonacci_count,
    last_digit_entropy
)


def build_features(
    ticket,
    context
):

    odd, even = odd_even(ticket)

    low, high = low_high(ticket)

    return {

        "coverage":
        weighted_coverage_score(
            ticket,
            context.pair_counter
        ),

        "sum":
        ticket_sum(ticket),

        "odd":
        odd,

        "even":
        even,

        "low":
        low,

        "high":
        high,

        "consecutive":
        consecutive_count(ticket),

        "hot_score":
        hot_score(
            ticket,
            context.frequency
        ),

        "cold_score":
        cold_score(
            ticket,
            context.frequency
        ),

        "prime_count":
        prime_count(ticket),

        "fibonacci_count":
        fibonacci_count(ticket),

        "entropy":
        last_digit_entropy(ticket),

        "avg_gap":
        average_gap(
            ticket,
            context.last_seen
        ),

        "max_gap":
        max_gap(
            ticket,
            context.last_seen
        ),

        "min_gap":
        min_gap(
            ticket,
            context.last_seen
        )

    }