import pytest

from src.services import get_dict_transaction
from src.utils import excel_in_df, get_current_dir_file

file = get_current_dir_file("data", "operations.xlsx", __file__)


@pytest.fixture
def data_date():
    return ["", "31.12.2025 10:10:10", "01.01.2026 00:00:00", "24.06.2026", "28.11.2025 10"], [2025, 2026]


@pytest.fixture
def data_df():
    df = excel_in_df(file)
    return df


@pytest.fixture
def data_dict():
    new_dict = get_dict_transaction(file)
    return new_dict


@pytest.fixture
def dict_transaction():
    return [
        {"Описание": "Тестовый  платеж"},
        {"Описание": "Payment"},
    ]


@pytest.fixture
def expenses_card():
    return {"cashback": 462.07, "last_digits": "1112", "total spent": 46207.08}
