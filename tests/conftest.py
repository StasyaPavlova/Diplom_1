import pytest
from unittest.mock import Mock
from .data import TEST_BUN, TEST_SAUCE, TEST_FILLING

@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_name.return_value = TEST_BUN["name"]
    bun.get_price.return_value = TEST_BUN["price"]
    return bun

@pytest.fixture
def mock_sauce():
    sauce = Mock()
    sauce.get_type.return_value = TEST_SAUCE["type"]
    sauce.get_name.return_value = TEST_SAUCE["name"]
    sauce.get_price.return_value = TEST_SAUCE["price"]
    return sauce

@pytest.fixture
def mock_filling():
    filling = Mock()
    filling.get_type.return_value = TEST_FILLING["type"]
    filling.get_name.return_value = TEST_FILLING["name"]
    filling.get_price.return_value = TEST_FILLING["price"]
    return filling

@pytest.fixture
def mock_ingredients(mock_sauce, mock_filling):
    return {
        TEST_SAUCE["type"]: mock_sauce,
        TEST_FILLING["type"]: mock_filling
    }
