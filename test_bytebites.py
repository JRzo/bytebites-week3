import pytest

from models import Customer, FoodItem, Menu, Transaction


@pytest.fixture
def sample_customer():
    return Customer("C001", "Avery")


@pytest.fixture
def sample_menu():
    menu = Menu()
    menu.allItems.extend(
        [
            FoodItem("F001", "Burger", 10.0, "Entree", 4.6),
            FoodItem("F002", "Soda", 5.0, "Drinks", 4.1),
            FoodItem("F003", "Cake", 7.5, "Desserts", 4.8),
        ]
    )
    return menu


def test_calculate_total_with_multiple_items():
    transaction = Transaction("T001")
    transaction.selectedItems.extend(
        [
            FoodItem("F010", "Burger", 10.0, "Entree", 4.0),
            FoodItem("F011", "Soda", 5.0, "Drinks", 3.9),
        ]
    )

    total = transaction.calculateTotal()

    assert total == 15.0
    assert transaction.totalCost == 15.0


def test_filter_by_category(sample_menu):
    drinks = sample_menu.filterByCategory("Drinks")

    assert len(drinks) == 1
    assert all(item.category == "Drinks" for item in drinks)


def test_order_total_is_zero_when_empty():
    transaction = Transaction("T002")

    total = transaction.calculateTotal()

    assert total == 0.0
    assert transaction.totalCost == 0.0


def test_filter_invalid_category(sample_menu):
    result = sample_menu.filterByCategory("Sandwiches")

    assert result == []
