from src.reports import spending_by_category
from src.services import get_dict_transaction, search_transfer
from src.utils import excel_in_df, get_current_dir_file
from views import main_page

file = get_current_dir_file("data", "operations.xlsx", __file__)

# Веб-страницы: Главная
print(main_page("31.12.2021 10:10:10"))

# Сервисы: Поиск переводов физическим лицам
print(search_transfer(get_dict_transaction(file), pattern=r"\b[А-Я][а-я]+\s[А-Я]\."))

# Отчеты: Траты по категории
print(spending_by_category(excel_in_df(file), category="Супермаркеты", date="31.12.2021 1:20:00"))
