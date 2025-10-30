import pytest
from freezegun import freeze_time

from src.views import main_page


@pytest.mark.parametrize("value", {"date1": "31.12.2021 10:10:10"})
@freeze_time("2025-10-10-10-10-00")
def test_main_page(value):
    assert "Доброе утро" in main_page(value)
