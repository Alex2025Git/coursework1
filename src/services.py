import re
import json

def get_transactions_fizlicam(dict_transaction: list[dict], pattern):
    """Функция возвращает JSON со всеми транзакциями, которые относятся к переводам физлицам"""
    #logger.info("Вызвана функция get_transactions_fizlicam")
    list_transactions_fl = []
    for trans in dict_transaction:
        if "Описание" in trans and re.match(pattern, trans["Описание"]):
            list_transactions_fl.append(trans)
    #logger.info(f"Найдено {len(list_transactions_fl)} транзакций, соответствующих паттерну")
    if list_transactions_fl:
        list_transactions_fl_json = json.dumps(list_transactions_fl, ensure_ascii=False)
        #logger.info(f"Возвращен JSON со {len(list_transactions_fl)} транзакциями")
        return list_transactions_fl_json
    else:
        #logger.info("Возвращен пустой список")
        return "[]"