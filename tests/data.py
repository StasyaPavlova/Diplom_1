TEST_BUN = {"name": "black bun", "price": 100}
TEST_SAUCE = {"type": "SAUCE", "name": "hot sauce", "price": 100}
TEST_FILLING = {"type": "FILLING", "name": "cutlet", "price": 100}

PRICE_TEST_CASES = [
    (100, [], 200),
    (100, [100], 300),
    (100, [100, 100], 400),
    (200, [100, 200], 700),
    (300, [100, 200, 300], 1200),
]
