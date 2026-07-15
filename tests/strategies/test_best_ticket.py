from strategies.best_ticket_strategy import (
    generate_best_ticket
)

ticket, score = (
    generate_best_ticket()
)

print(
    "Ticket:",
    ticket
)

print(
    "Score:",
    score
)