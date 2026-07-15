from seasons import calculate
import pytest
from datetime import date,datetime,timedelta

def test_invalidsep():
    with pytest.raises(ValueError):
        calculate(datetime.strptime("2026.02.12","%Y-%m-%d").date())

def test_invalidmonth():
    with pytest.raises(ValueError):
        calculate(datetime.strptime("2026-20-12","%Y-%m-%d").date())

def test_invalidtype():
    with pytest.raises(ValueError):
        calculate(datetime.strptime("2026-July-12","%Y-%m-%d").date())

def test_validinput():
    year=date.today()-timedelta(days=365)
    assert calculate(year)==525600



