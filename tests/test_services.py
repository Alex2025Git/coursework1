from unittest.mock import patch

from src.services import search_transfer
from src.utils import get_current_dir_file

file = get_current_dir_file("data", "operations.xlsx", __file__)


def test_search_transfer(data_dict):
    assert (
        search_transfer(data_dict, pattern=r"\b[А-Я][а-я]+\s[А-Я]\.")[0:40]
        == '[{"Дата операции": "31.12.2021 00:12:53"'
    )
    assert search_transfer(data_dict, pattern=r"\.") == []


@patch("json.dumps")
def test_search_transfer2(get_mock, dict_transaction):
    pattern = r"[А-Я]+"
    get_mock.return_value = dict_transaction
    result = search_transfer(dict_transaction, pattern)
    get_mock.assert_called_once()
    get_mock.assert_called_with([dict_transaction[0]], ensure_ascii=False)
    assert result == dict_transaction
