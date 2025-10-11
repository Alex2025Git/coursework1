from typing import Any
from unittest.mock import patch, MagicMock

import src.utils as utils

@patch("requests.get")
def test_get_exchange_rate(mock_get: Any) -> None:
    """
    Проверка функции get_exchange_rate, которая
    принимает дату в формате 2025-08-20, список кодов валюты и код валюты обмена
    и возвращает список курсов обмена на дату
    :param mock_get: Фикстура заменяющая requests.get
    :return: список курсов обмена на дату
    """
    # Создаем фиктивный ответ от API

    mock_response = MagicMock()
    mock_response.json.return_value = {
        "data": {
            "USD": 80.44,
            "EUR": 94.55
        },
        "status_code": 200
    }

    mock_get.return_value = mock_response

    # Тестируем реальную функцию

    result = utils.get_exchange_rate("2025-08-20", ["USD", "EUR"], "RUB")

    # Проверяем результат
    assert result == [
        {"currency": "USD", "rate": 80.44},
        {"currency": "EUR", "rate": 94.55}
    ]

@patch("requests.get")
def test_get_exchange_rate_err(mock_get: Any) -> None:

    """
    Проверяет работу функции get_exchange_rate при возникновении ошибки
    :param mock_get: Фикстура, заменяющая requests.get
    :return: ничего не возвращает
    """
    mock_get.side_effect = Exception("Искусственная ошибка при обращении к API")

    result = utils.get_exchange_rate("2025-08-20", ["USD", "EUR"], "RUB")

    assert result == [
        {"currency": "USD", "rate": 0.0},
        {"currency": "EUR", "rate": 0.0}
    ]

