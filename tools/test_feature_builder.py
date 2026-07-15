from core.repository import get_all_draw_objects
from core.history_context import HistoryContext
from core.candidate_generator import generate_candidates
from core.feature_builder import build_features

history = get_all_draw_objects()

context = HistoryContext(history)

tickets = generate_candidates(10)

for i, ticket in enumerate(tickets, 1):

    print("=" * 60)
    print(f"Ticket {i}: {ticket}")
    print(build_features(ticket, context))