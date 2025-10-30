from datetime import datetime
from typing import Any, Callable, Optional

import pandas as pd
from dateutil.relativedelta import relativedelta

from src.utils import get_current_dir_file, get_logging

logger_reports = get_logging(__file__)


def log(filename: None = None) -> Callable[[str], Callable[[tuple[Any, ...], dict[str, Any]], Optional[Any]]]:
    """Декоратор,который делает запись о результате выолнения функици-отчета в файл"""
    logger_reports.info(f"Запуск декоратор log с параметром filename: {filename}")

    def wrapper(function) -> Callable[[tuple[Any, ...], dict[str, Any]], Optional[Any]]:
        def func_inner(*args, **kwargs):
            result_func = None
            try:
                result_func = function(*args, **kwargs)
                result = f"{function.__name__} ok"
            except Exception as errors:
                logger_reports.error(f"Ошибка, декоратор log: {errors}")
                result = f"{function.__name__} " f"error: {type(errors).__name__}. " f"Inputs: {args}, {kwargs}"
            if filename is None:
                filelog = get_current_dir_file("logs", "reports.log", __file__)
                logger_reports.info(f"filename установлено значение по умолчанию: {filelog}")
            else:
                filelog = filename
            str_date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            logger_reports.info("Успешное завершение log. Записываем результат в файл, формат json")
            with open(filelog, "a", encoding="utf-8") as file_log:
                file_log.write(
                    str_date + " " + result + "\n" + result_func.to_json(orient="records", force_ascii=False) + "\n"
                )
                return result_func

        return func_inner

    return wrapper


@log()
def spending_by_category(transactions: pd.DataFrame, category: str, date: [str] = None) -> pd.DataFrame:
    """Функция возвращает траты по заданной категории за последние три месяца (от переданной даты)"""
    logger_reports.info("Запуск функция spending_by_category")
    if date is None:
        end_date = datetime.now()
    else:
        end_date = get_date(date)
    start_data = end_date - relativedelta(months=3)
    transactions_by_category = transactions.loc[
        (pd.to_datetime(transactions["Дата операции"], dayfirst=True) >= start_data)
        & (pd.to_datetime(transactions["Дата операции"], dayfirst=True) <= end_date)
        & (transactions["Категория"] == category)
    ]
    logger_reports.info("Успешное завершение выполнения spending_by_category. Возвращаем данные по тратам")
    return transactions_by_category


def get_date(data: str) -> datetime:
    """Функция преобразования даты"""
    logger_reports.info(f"Запуск функции get_data, с параметром data: {data}")
    try:
        data_obj = datetime.strptime(data, "%d.%m.%Y %H:%M:%S")
        logger_reports.info(f"Успешное заврешение get_data. Возвращаем объект datetime: {data_obj}")
        return data_obj
    except ValueError:
        logger_reports.error(f"Ошибка преобразования даты: {ValueError}")
        raise ValueError
