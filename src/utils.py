import  requests
import os

from dotenv import load_dotenv


def get_exchange_rate(date_str: str, currency_from: list[str], currency_to: str) -> list[dict]:

    """
    Функция принимает дату в формате 2025-08-20, список кодов валюты и код валюты обмена
    и возвращает список курсов обмена на дату
    :param date_str: дата в формате 2025-08-20
    :param currency_from: список кодов валюты - например USD, EUR
    :param currency_to: код валюты обмена - например RUB
    :return: список курсов обмена на дату
    """

    load_dotenv()
    api_key = str(os.getenv("API_KEY"))
    base_url = "https://api.freecurrencyapi.com/v1/latest"  # Для текущих курсов
    result_list = []
    for i in currency_from:
        try:
            response = requests.get(base_url, params={"apikey": api_key, "base_currency": i, 'date': date_str})
            if response.status_code == 200:
                data = response.json()
                result_rate = round(data["data"].get(currency_to, 0.0), 2)
            else:
                result_rate = 0.0
        except Exception:
            result_rate = 0.0
        result_list.append({"currency": i, "rate": result_rate})

    return result_list