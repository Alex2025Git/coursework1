import pandas as pd
import datetime as dt


def spending_by_category(df_transactions: pd.DataFrame, category: str, date: [str] = None) -> pd.DataFrame:
    """Функция возвращает траты по заданной категории за последние три месяца (от переданной даты)"""
    if date is None:
        fin_data = dt.datetime.now()
    else:
        fin_data = get_data(date)
    start_data = fin_data.replace(hour=0, minute=0, second=0, microsecond=0) - datetime.timedelta(days=91)
    transactions_by_category = df_transactions.loc[
        (pd.to_datetime(df_transactions["Дата операции"], dayfirst=True) <= fin_data)
        & (pd.to_datetime(df_transactions["Дата операции"], dayfirst=True) >= start_data)
        & (df_transactions["Категория"] == category)
    ]
    return transactions_by_category


def get_data(data: str) -> dt.datetime:
    """Функция преобразования даты"""
    #logger.info(f"Получена строка даты: {data}")
    try:
        data_obj = dt.datetime.strptime(data, "%d.%m.%Y %H:%M:%S")
        #logger.info(f"Преобразована в объект datetime: {data_obj}")
        return data_obj
    except ValueError as e:
        #logger.error(f"Ошибка преобразования даты: {e}")
        raise e