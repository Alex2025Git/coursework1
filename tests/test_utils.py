import os
from unittest import mock
from unittest.mock import patch

import pandas as pd
import pytest
from dotenv import load_dotenv
from freezegun import freeze_time

from src.utils import (current_hour_greeting, excel_in_df, external_currency_rates, external_stock_prices,
                       get_current_dir_file, get_user_setting, reading_transactions_excel, top_transaction)

file_usr_settings = get_current_dir_file("", "user_settings.json", __file__)


@patch("pandas.read_excel")
def test_excel_in_df(get_mock):
    df_mock = pd.DataFrame({"test_data": ["Тест1", 5000, "0"]})
    get_mock.return_value = df_mock
    result = excel_in_df("test_file.xlsx")

    assert result["test_data"][0] in df_mock["test_data"][0]
    assert result["test_data"][2] == df_mock["test_data"][2]


@freeze_time("2025-10-10-00-10-00")
def test_current_hour_greeting_night():
    assert current_hour_greeting() == "Доброй ночи"


@freeze_time("2025-10-10-18-10-00")
def test_current_hour_greeting_evening():
    assert current_hour_greeting() == "Добрый вечер"


@freeze_time("2025-10-10-08-10-00")
def test_current_hour_greeting_morning():
    assert current_hour_greeting() == "Доброе утро"


@freeze_time("2025-10-10-13-10-00")
def test_current_hour_greeting_afternoon():
    assert current_hour_greeting() == "Добрый день"


@patch("json.load")
def test_get_user_setting(get_mock):
    dict_mock = {"user_currencies": ["1"], "user_stocks": ["1"]}
    new_tuple = (["1"], ["1"])
    get_mock.return_value = dict_mock
    assert get_user_setting(file_usr_settings) == new_tuple


def test_reading_transactions_excel(data_df, expenses_card):
    result = reading_transactions_excel(data_df)
    assert result[0] == expenses_card


@patch("requests.get")
def test_external_transaction_amount(mock_get):
    load_dotenv()
    token = os.getenv("stock_prices_API_KEY")
    mock_response = mock.Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"price": 120, "ticker": "AAPL"}
    mock_get.return_value = mock_response

    assert external_stock_prices(["AAPL"]) == [{"price": 120, "stock": "AAPL"}]
    mock_get.assert_called_once_with(
        "https://api.api-ninjas.com/v1/stockprice?ticker=AAPL", headers={"X-Api-Key": token}
    )

    mock_response = mock.Mock()
    mock_response.status_code = 400
    mock_response.json.return_value = []
    mock_response.text = "Неверный запрос"
    mock_get.return_value = mock_response
    assert external_stock_prices(["AAPL"]) == []


@patch("requests.get")
def test_external_currency_rates(mock_get):
    load_dotenv()
    token = os.getenv("currency_rates_API_KEY")
    mock_response = mock.Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"conversion_rates": {"RUB": 100.256}}
    mock_get.return_value = mock_response

    assert external_currency_rates(["USD"]) == [{"currency": "USD", "rate": 100.26}]
    mock_get.assert_called_once_with(f"https://v6.exchangerate-api.com/v6/{token}/latest/USD")

    mock_response = mock.Mock()
    mock_response.status_code = 400
    mock_response.json.return_value = []
    mock_response.text = "Неверный запрос"
    mock_get.return_value = mock_response
    assert external_currency_rates(["AAPL"]) == []


@pytest.mark.parametrize(
    "value",
    [
        {
            "amount": -190044.51,
            "category": "Переводы",
            "date": "21.03.2019",
            "description": "Перевод Кредитная карта. ТП 10.2 RUR",
        }
    ],
)
def test_top_transaction(data_df, value):
    result = top_transaction(data_df)
    assert result[0] == value
