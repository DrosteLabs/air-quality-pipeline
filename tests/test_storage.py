from datetime import date

import pytest

from airpipe.storage import build_raw_key

DAY = date(2026, 12, 29)


def test_builds_the_key():
    assert build_raw_key("openaq", DAY, 1) == "raw/openaq/dt=2026-12-29/page=0001.json"


def test_month_and_day_are_zero_padded():
    assert build_raw_key("openaq", date(2027, 1, 5), 1) == "raw/openaq/dt=2027-01-05/page=0001.json"


def test_uses_the_given_source_and_page():
    assert build_raw_key("open_meteo", DAY, 12) == "raw/open_meteo/dt=2026-12-29/page=0012.json"


def test_is_idempotent():
    assert build_raw_key("openaq", DAY, 3) == build_raw_key("openaq", DAY, 3)


@pytest.mark.parametrize("page", [0, -1])
def test_rejects_invalid_pages(page):
    with pytest.raises(ValueError):
        build_raw_key("openaq", DAY, page)
