import pytest
from unittest.mock import Mock
from burger import Burger

class TestBurger:
    def test_create_new_burger(self):
        burger = Burger()

        assert burger.bun is None
        assert len(burger.ingredients)== 0


    def test_set_bun(self):
        burger = Burger()

        mock_bun = Mock()
        burger.set_buns(mock_bun)

        assert burger.bun == mock_bun


    def test_add_ingridient(self):
        burger = Burger()

        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)

        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient

    @pytest.mark.parametrize("initial_count, remove_index, expected_count", [
        (3, 0, 2), (3, 1, 2), (3, 2, 2), (1, 0, 0)])
    def test_remove_ingridient(self, initial_count, remove_index, expected_count):
        burger = Burger()

        for _ in range(initial_count):
            burger.add_ingredient(Mock())

        ingredient_to_remove = burger.ingredients[remove_index]
        burger.remove_ingredient(remove_index)

        assert len(burger.ingredients) == expected_count
        assert ingredient_to_remove not in burger.ingredients

    @pytest.mark.parametrize("initial_index, new_index", [(0, 2), (2, 0), (0, 1)])
    def test_move_ingredient(self, initial_index, new_index):
        burger = Burger()

        mock_1 = Mock()
        mock_1.name = "Мясо"
        mock_2 = Mock()
        mock_2.name = "Сыр"
        mock_3 = Mock()
        mock_3.name = "Соус"

        burger.add_ingredient(mock_1)
        burger.add_ingredient(mock_2)
        burger.add_ingredient(mock_3)

        ingredient_to_move = burger.ingredients[initial_index]
        burger.move_ingredient(initial_index, new_index)

        assert burger.ingredients[new_index] == ingredient_to_move

    @pytest.mark.parametrize("bun_price, ingredients_prices, expected_total", [
        (100, [100, 200], 500), (200, [100], 500), (300, [], 600)])
    def test_get_price(self, bun_price, ingredients_prices, expected_total):
        burger = Burger()

        mock_bun = Mock()
        mock_bun.get_price.return_value = bun_price
        burger.set_buns(mock_bun)

        for price in ingredients_prices:
            mock_ingredient = Mock()
            mock_ingredient.get_price.return_value = price
            burger.add_ingredient(mock_ingredient)

        assert burger.get_price() == expected_total


    def test_get_receipt(self):
        burger = Burger()

        mock_bun = Mock()
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100
        burger.set_buns(mock_bun)

        mock_ingredient = Mock()
        mock_ingredient.get_name.return_value = "hot sauce"
        mock_ingredient.get_type.return_value = "SAUCE"
        mock_ingredient.get_price.return_value = 100
        burger.add_ingredient(mock_ingredient)

        expected_receipt = (
            "(==== black bun ====)\n"
            "= sauce hot sauce =\n"
            "(==== black bun ====)\n"
            "\n"
            "Price: 300"
        )
        assert burger.get_receipt() == expected_receipt