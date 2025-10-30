import pytest

from src.reports import get_date, spending_by_category


def test_get_date(data_date):
    # корректная дата
    assert get_date(data_date[0][2]).year == data_date[1][1]
    try:
        # не корректная дата
        assert get_date(data_date[0][1]).year == data_date[1][0]
    except ValueError:
        print("Возникла ошибка ValueError, при попытке преобразовать дату")


@pytest.mark.parametrize(
    "value, expected",
    [
        (
            [
                "Супермаркеты",
                "31.12.2021 1:20:00",
                "Колхоз",
                "02.01.2018 08:27:49",
            ],
            ["Категория", "Супермаркеты"],
        )
    ],
)
def test_spending_by_category(data_df, value, expected):
    # за указанный период есть данные по категории "Супермаркеты"
    assert (
        spending_by_category(data_df, category=value[0], date=value[1]).to_dict(orient="records")[0].get(expected[0])
        == expected[1]
    )
    # за указанный период нет данных по категории "Колхоз"
    assert spending_by_category(data_df, category=value[2], date=value[3]).to_dict(orient="records") == []


"""def test_print_mixin(capsys):
#datetime.strptime(data_date[1], "%d.%m.%Y %H:%M:%S")
    Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
    message = capsys.readouterr()
    assert message.out.strip() == "Product(Samsung Galaxy S23 Ultra, 256GB, Серый цвет, 200MP камера, 180000.0, 5)"
    try:
        Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 0)
    except ValueError:
        print("Возникла ошибка ValueError, при попытке добавить продукт с нулевым количеством")"""
