import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from .data import TEST_BUN, TEST_SAUCE, TEST_FILLING, PRICE_TEST_CASES

class TestBurger:

    def test_set_buns(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        assert burger.bun is mock_bun

    @pytest.mark.parametrize("ingredient_type", [TEST_SAUCE["type"], TEST_FILLING["type"]])
    def test_add_ingredient(self, ingredient_type, mock_ingredients):
        burger = Burger()
        ingredient = mock_ingredients[ingredient_type]
        burger.add_ingredient(ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] is ingredient

    def test_remove_ingredient(self, mock_sauce, mock_filling):
        burger = Burger()
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        burger.remove_ingredient(0)
        assert burger.ingredients == [mock_filling]

    def test_move_ingredient(self, mock_sauce, mock_filling):
        burger = Burger()
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        burger.move_ingredient(0, 1)
        assert burger.ingredients == [mock_filling, mock_sauce]

    @pytest.mark.parametrize("bun_price, ingredient_prices, expected", PRICE_TEST_CASES)
    def test_get_price(self, bun_price, ingredient_prices, expected):
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = bun_price
        bun.get_name.return_value = TEST_BUN["name"]
        burger.set_buns(bun)
        for price in ingredient_prices:
            ingredient = Mock()
            ingredient.get_price.return_value = price
            ingredient.get_name.return_value = "x"
            ingredient.get_type.return_value = "SAUCE"
            burger.add_ingredient(ingredient)
        assert burger.get_price() == expected

    def test_get_receipt(self, mock_bun, mock_sauce, mock_filling):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        expected_lines = [
            f"(==== {TEST_BUN['name']} ====)",
            f"= {TEST_SAUCE['type'].lower()} {TEST_SAUCE['name']} =",
            f"= {TEST_FILLING['type'].lower()} {TEST_FILLING['name']} =",
            f"(==== {TEST_BUN['name']} ====)\n",
            f"Price: {burger.get_price()}",
        ]
        assert burger.get_receipt() == "\n".join(expected_lines)
