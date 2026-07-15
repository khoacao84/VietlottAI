from core.importer import import_draws

draws = [

    {
        "draw_id": 2001,
        "draw_date": "2026-01-01",
        "numbers": [1,2,3,4,5,6],
        "special": 7
    },

    {
        "draw_id": 2002,
        "draw_date": "2026-01-02",
        "numbers": [8,9,10,11,12,13],
        "special": 14
    }

]

import_draws(draws)