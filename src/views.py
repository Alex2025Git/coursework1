import datetime
import os
import json

import pandas as pd
from pandas.core.interchange.dataframe_protocol import DataFrame
import requests
from dotenv import load_dotenv

transaction_normalize = []

def main_page(date_time=None):
    print(current_hour_greeting())
    print(reading_transactions_excel(reader_transaction_excel('C:/Users/HomePC/PycharmProjects/coursework1/data/operations.xlsx')))
    print(top_transaction(reader_transaction_excel('C:/Users/HomePC/PycharmProjects/coursework1/data/operations.xlsx')))

def current_hour_greeting():
    current_hour = datetime.datetime.now().hour
    if current_hour in [0,1,2,3,4,5]:
        greeting = 'Доброй ночи'
    elif current_hour in [6,7,8,9,10,11]:
        greeting =  'Доброе утро'
    elif current_hour in [12,13,14,15,16,17]:
        greeting =  'Доброе день'
    else:
        greeting = 'Добрый вечер'

    return greeting


def reader_transaction_excel(path) -> pd.DataFrame:
    """Функция принимает на вход путь до файла и возвращает датафрейм"""
    df_transactions = pd.read_excel(path)

    return df_transactions


def reading_transactions_excel(excel_data: DataFrame) -> list:
    """Функция, возвращающая расходы по каждой карте"""

    df = excel_data.where(pd.notnull(excel_data), None)
    condition = (df['Сумма платежа'] < 0)
    result = df.loc[condition]
    grouped = result.groupby('Номер карты')
    aggregated = grouped.agg('Сумма платежа').sum()
    card_dict = aggregated.to_dict()
    expenses_cards = [normalize_transaction(card, expenses) for card, expenses in card_dict.items()]

    return expenses_cards


def normalize_transaction(card, expenses):
    """Функция принимает в качестве аргумента словарь с данными по транзакции и
    возвращаетя нормализованные данные"""
    transactions = [{"last_digits": card[1:], "total spent": abs(expenses), "cashback": abs(round(expenses / 100, 2))}]

    return transactions

def top_transaction(df_transactions):
    """Функция вывода топ 5 транзакций по сумме платежа"""

    top_transactions = df_transactions.sort_values(by="Сумма платежа", ascending=True).iloc[:5]

    result_top_transaction = top_transactions.to_dict(orient="records")
    top_transaction_list = []
    for transaction in result_top_transaction:
        top_transaction_list.append(
            {
                "date": str(
                    (datetime.datetime.strptime(transaction["Дата операции"], "%d.%m.%Y %H:%M:%S"))
                    .date()
                    .strftime("%d.%m.%Y")
                ).replace("-", "."),
                "amount": transaction["Сумма платежа"],
                "category": transaction["Категория"],
                "description": transaction["Описание"],
            }
        )

    return top_transaction_list


def get_user_setting(path):
    """Функция перевода настроек пользователя(курс и акции) из json объекта"""
    #logger.info(f"Вызвана функция с файлом {path}")
    with open(path, "r", encoding="utf-8") as file_settings:
        user_settings = json.load(file_settings)
        #logger.info("Получены настройки пользователя")
    return user_settings["user_currencies"], user_settings["user_stocks"]


def external_stock_prices(code):
    #symbol = 'AAPL'
    # Загрузка переменных из .env-файла
    load_dotenv()
    # Получение значения переменной API_KEY из .env-файла
    token = os.getenv("stock_prices_API_KEY")
    api_url = f'https://api.api-ninjas.com/v1/stockprice?symbol={code}'
    response = requests.get(api_url, headers={'X-Api-Key': token})
    if response.status_code == requests.codes.ok:
        print(response.text)
    else:
        print("Error:", response.status_code, response.text)


def external_currency_rates(amount, code):
    """
    Функция принимает в качестве аргументов валюту и ее сумму,
    Возвращает количестово в рублях
    """
    # Загрузка переменных из .env-файла
    load_dotenv()
    # Получение значения переменной API_KEY из .env-файла
    token = os.getenv("currency_rates_API_KEY")
    url = "https://api.apilayer.com/exchangerates_data/convert"

    payload = {"amount": amount, "from": code, "to": "RUB"}
    headers = {"apikey": f"{token}"}
    response = requests.get(url, headers=headers, params=payload)
    status_code = response.status_code
    result = response.json()
    if status_code == 200:
        get_result = result.get("result")
        return float(get_result)
    return result





main_page()

'''
По каждой карте:
последние 4 цифры карты;
общая сумма расходов;
кешбэк (1 рубль на каждые 100 рублей).
Топ-5 транзакций по сумме платежа.'''


'''def spending_by_category(transactions, category, date = None) -> pd.DataFrame:
    """Функция формирует отчет "траты по категориям" по заданной пользователем категории,
    в период за 3 месяца от указанной пользователем даты. Если дата отсутствует, то берется текущая дата """

    if date is None:
        date = datetime.now()
        logger.info(f"Дата ввода отсутствует. Отчет формируется от {date} даты")
    else:
        date = datetime.strptime(date, '%d.%m.%Y')
    print(date)
    three_months_ago = date - timedelta(days=90)

    transactions['Дата операции'] = pd.to_datetime(transactions['Дата операции'])
    filtered_transactions = transactions[(transactions['Дата операции'] >= three_months_ago) & (transactions['Категория'] == category)]

    filtered_transactions['Дата операции'] = filtered_transactions['Дата операции'].dt.strftime('%d.%m.%Y %H:%M:%S')
    output = filtered_transactions[['Дата операции', 'Сумма операции', 'Категория']]

    return output


transactions = pd.read_excel(input_file)
category = "Супермаркеты"
date = input("Введите дату: ")

result = spending_by_category(transactions, category, date)
print(result)'''