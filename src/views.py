import json

from src.utils import (current_hour_greeting, excel_in_df, external_currency_rates, external_stock_prices,
                       get_current_dir_file, get_logging, get_user_setting, reading_transactions_excel,
                       top_transaction)

logger_views = get_logging(__file__)


def main_page(date_time: str) -> str:
    logger_views.info(f'Запуск функции main_page с параметром "{date_time}"')
    file_excel = get_current_dir_file("data", "operations.xlsx", __file__)

    file_usr_settings = get_current_dir_file("", "user_settings.json", __file__)
    usr_setting = get_user_setting(file_usr_settings)

    logger_views.info(f'Получены пользовательских настроек из файла: "{file_usr_settings}"')

    data_file = excel_in_df(file_excel)
    logger_views.info(f'Получение данных для обработки из файла "{file_excel}"')
    logger_views.info("Получение данных greeting, cards,top_transactions, currency_rates, stock_prices")
    data = {
        "greeting": current_hour_greeting(),
        "cards": reading_transactions_excel(data_file),
        "top_transactions": top_transaction(data_file),
        "currency_rates": external_currency_rates(usr_setting[0]),
        "stock_prices": external_stock_prices(usr_setting[1]),
    }
    logger_views.info("Завершение main_page. Возвращаем данные в формате json")

    return json.dumps(data, ensure_ascii=False)
