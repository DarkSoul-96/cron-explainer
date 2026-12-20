import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from cron_explainer import explain, parse_field
import pytest

def test_weekday_morning():
    en,ar=explain("30 9 * * 1-5")
    assert "09:30" in en and "Monday" in en and "Friday" in en
    assert "الاثنين" in ar
def test_every_15():
    en,_=explain("*/15 * * * *"); assert "every 15 minutes" in en
def test_daily_alias():
    en,_=explain("@daily"); assert "00:00" in en
def test_month_name():
    en,ar=explain("0 0 1 JAN *"); assert "January" in en and "يناير" in ar
def test_dow_name_sunday7():
    en,_=explain("0 12 * * 7"); assert "Sunday" in en
def test_list_hours():
    en,_=explain("0 9,18 * * *"); assert "09:00" in en and "18:00" in en
def test_range_step():
    assert parse_field("1-10/3",0,59)==[1,4,7,10]
def test_invalid_count():
    with pytest.raises(ValueError): explain("* * *")
def test_invalid_range():
    with pytest.raises(ValueError): explain("99 * * * *")
def test_every_minute():
    en,ar=explain("* * * * *"); assert "every minute" in en
