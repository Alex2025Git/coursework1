import json
import re
from typing import Union

import pandas as pd

from src.utils import get_logging

logger_services = get_logging(__file__)


def search_transfer(dict_transfer: list[dict], pattern: str) -> Union[str, list]:
    """Функция возвращает JSON со всеми транзакциями, которые относятся к переводам физическим лицам"""
    logger_services.info("Запуск функция search_transfer")
    list_transfer = []
    for i in dict_transfer:
        if "Описание" in i and re.match(pattern, i["Описание"]):
            list_transfer.append(i)
    logger_services.info(f"Найдено {len(list_transfer)} транзакций, соответствующих паттерну: {pattern}")
    if list_transfer:
        list_transactions = json.dumps(list_transfer, ensure_ascii=False)
        logger_services.info("Завершение search_transfer. Возвращаем данные по транзациям")
        return list_transactions
    else:
        logger_services.info("Завершение search_transfer. Возвращен пустой список, нет данных")
        return []


def get_dict_transaction(file_path: str) -> list[dict]:
    """Функция преобразовывающая DataFrame в [Dict]"""
    logger_services.info(f"Запуск функции get_dict_transaction, в параметре передан file_path: {file_path}")
    try:
        df = pd.read_excel(file_path)
        logger_services.info(f"Файл {file_path}  прочитан, получен DataFrame")
        dict_transaction = df.to_dict(orient="records")
        logger_services.info("Успешное завершение get_dict_transaction. DataFrame преобразован в List[Dict]")
        return dict_transaction
    except FileNotFoundError:
        logger_services.error(f"Ошибка файл по указанному пути: {file_path} не найден!")
        raise
    except Exception:
        logger_services.error(f"Произошла ошибка: {str(Exception)}")
        raise
