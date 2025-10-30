import json
import logging
import os
from datetime import datetime

import pandas as pd
import requests
from dotenv import load_dotenv


def get_current_dir_file(name_dir: str, name_file: str, path: str) -> str:
    current_dir = os.path.dirname(path)
    file_log = os.path.join(current_dir, "..", name_dir, name_file)
    return file_log


def get_logging(modul_path: str) -> logging.Logger:
    name_file = modul_path[modul_path.find("src") + 4: modul_path.find(".py")]

    # Создаем логгер
    logger = logging.getLogger(name_file + ".py")
    # Задаем уровень
    logger.setLevel(logging.INFO)
    # Создаем хендлер для вывода в файл
    file_handler = logging.FileHandler(get_current_dir_file("logs", name_file + ".log", modul_path), "w", "utf-8")
    # Создаем формататер
    file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s: %(message)s")
    # Устанавлеваем форматер
    file_handler.setFormatter(file_formatter)
    # Устанавлеваем форматер добавляем хендлер
    logger.addHandler(file_handler)

    return logger


logger_utils = get_logging(__file__)


def current_hour_greeting() -> str:
    logger_utils.info("Запуск функции current_hour_greeting")
    current_hour = datetime.now().hour
    if current_hour in [0, 1, 2, 3, 4, 5]:
        greeting = "Доброй ночи"
    elif current_hour in [6, 7, 8, 9, 10, 11]:
        greeting = "Доброе утро"
    elif current_hour in [12, 13, 14, 15, 16, 17]:
        greeting = "Добрый день"
    else:
        greeting = "Добрый вечер"
    logger_utils.info(f'Завершение current_hour_greeting. Возвращаем  greeting = "{greeting}"')
    return greeting


def excel_in_df(path: str) -> pd.DataFrame:
    """Функция принимает на вход путь до файла и возвращает датафрейм"""
    logger_utils.info(f'Запуск функции excel_in_df с параметром "{path}"')
    df_transactions = pd.read_excel(path)
    logger_utils.info("Завершение excel_in_df. Возвращаем датафрейм")
    return df_transactions


def reading_transactions_excel(excel_data: pd.DataFrame) -> list:
    """Функция, возвращающая расходы по каждой карте"""
    logger_utils.info("Запуск функции reading_transactions_excel")
    df = excel_data.where(pd.notnull(excel_data), None)
    condition = df["Сумма платежа"] < 0
    result = df.loc[condition]
    grouped = result.groupby("Номер карты")
    aggregated = grouped.agg("Сумма платежа").sum()
    card_dict = aggregated.to_dict()
    logger_utils.info("Запуск нормализация данных normalize_transaction")
    expenses_cards = [normalize_transaction(card, expenses) for card, expenses in card_dict.items()]
    logger_utils.info("Завершение нормализация данных normalize_transaction")
    logger_utils.info("Завершение reading_transactions_excel. Возвращаем данные расходов по каждой карте")

    return expenses_cards


def normalize_transaction(card: str, expenses: int) -> dict:
    """Функция принимает в качестве аргумента словарь с данными по транзакции и
    возвращаетя нормализованные данные"""
    logger_utils.info("Идет процесс нормализация данных")
    transactions = {"last_digits": card[1:], "total spent": abs(expenses), "cashback": abs(round(expenses / 100, 2))}

    return transactions


def top_transaction(df_transactions: pd.DataFrame) -> list:
    """Функция вывода топ 5 транзакций по сумме платежа"""
    logger_utils.info("Запуск функции top_transaction")
    top_transactions = df_transactions.sort_values(by="Сумма платежа", ascending=True).iloc[:5]
    logger_utils.info("Получили топ 5 транзакций")
    result_top_transaction = top_transactions.to_dict(orient="records")
    logger_utils.info("Преобразовали в словарь")
    top_transaction_list = []
    logger_utils.info("Создание списка топ 5 транзаций, нормализация данных")
    for transaction in result_top_transaction:
        top_transaction_list.append(
            {
                "date": str(
                    (datetime.strptime(transaction["Дата операции"], "%d.%m.%Y %H:%M:%S")).date().strftime("%d.%m.%Y")
                ).replace("-", "."),
                "amount": transaction["Сумма платежа"],
                "category": transaction["Категория"],
                "description": transaction["Описание"],
            }
        )
    logger_utils.info("Завершение top_transaction. Возвращаем данные топ 5 транзакций по сумме платежа")
    return top_transaction_list


def get_user_setting(path: str) -> tuple:
    """Функция перевода настроек пользователя(курс и акции) из json объекта"""
    logger_utils.info(f"Запуск функции get_user_setting с параметром path: {path}")
    with open(path, "r", encoding="utf-8") as file_settings:
        user_settings = json.load(file_settings)
        logger_utils.info("Завершение get_user_setting. Получены настройки пользователя")
    return user_settings["user_currencies"], user_settings["user_stocks"]


def external_stock_prices(code: list) -> list:
    """
    Функция принимает в качестве аргументов акции,
    Возвращает количестово в рублях
    """
    logger_utils.info(f"Запуск функции external_stock_prices с параметром {code}")
    new_list = list()
    load_dotenv()
    logger_utils.info("Получение значения переменной stock_prices_API_KEY из .env-файла")
    token = os.getenv("stock_prices_API_KEY")
    for i in code:
        logger_utils.info(f"Формирование запроса на получение данных по акции: {i}")
        api_url = f"https://api.api-ninjas.com/v1/stockprice?ticker={i}"
        response = requests.get(api_url, headers={"X-Api-Key": token})
        if response.status_code == requests.codes.ok:
            logger_utils.info("Запрос успешно обработан код 200")
            data_response = response.json()
            new_list.append({"stock": data_response.get("ticker"), "price": data_response.get("price")})
        else:
            logger_utils.error(f"Ошибка при обработке запроса {response.status_code, response.text}")
            print("Error:", response.status_code, response.text)
    logger_utils.info(f"Завершение external_stock_prices. Возвращаем данные : {new_list}")
    return new_list


def external_currency_rates(code: list) -> list:
    """
    Функция принимает в качестве аргументов валюту,
    Возвращает количестово в рублях
    """
    logger_utils.info(f"Запуск функции external_currency_rates с параметром {code}")
    new_list = list()
    # Загрузка переменных из .env-файла
    load_dotenv()
    # Получение значения переменной API_KEY из .env-файла
    logger_utils.info("Получение значения переменной currency_rates_API_KEY из .env-файла")
    token = os.getenv("currency_rates_API_KEY")

    for i in code:
        logger_utils.info(f"Формирование запроса на получение данных по валюте: {i}")
        response = requests.get(f"https://v6.exchangerate-api.com/v6/{token}/latest/{i}")
        status_code = response.status_code
        result = response.json()
        if status_code == 200:
            logger_utils.info("Запрос успешно обработан код 200")
            new_list.append({"currency": i, "rate": round(result.get("conversion_rates").get("RUB"), 2)})
        else:
            logger_utils.error(f"Ошибка при обработке запроса {status_code, response.text}")
            print("Error:", status_code, response.text)
    logger_utils.info(f"Завершение external_currency_rates. Возвращаем данные : {new_list}")
    return new_list
