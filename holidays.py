from datetime import date, timedelta


def get_nth_weekday_of_month_in_year(n, weekday, month, year):
    """Return the nth weekday of month for given year."""
    first_of_month = date(year, month, 1)
    day_of_week = first_of_month.weekday()  # 0 for Monday, 6 for Sunday
    first_weekday = first_of_month + timedelta(days=(weekday - day_of_week) % 7)
    nth_weekday = first_weekday + timedelta(weeks=n - 1)
    return nth_weekday


def get_last_weekday_of_month_in_year(weekday, month, year):
    """Return the last given weekday of the specified month and year."""
    if month == 12:
        first_of_next_month = date(year + 1, 1, 1)
    else:
        first_of_next_month = date(year, month + 1, 1)
    last_of_month = first_of_next_month - timedelta(days=1)

    days_back = (last_of_month.weekday() - weekday) % 7
    return last_of_month - timedelta(days=days_back)


def get_columbusday(year):
    """Return Columbus Day (the second Monday of October) for given year."""
    return get_nth_weekday_of_month_in_year(2, 0, 10, year)


def get_fathersday(year):
    """Return Father's Day (the third Sunday of June) for given year."""
    return get_nth_weekday_of_month_in_year(3, 6, 6, year)


def get_laborday(year):
    """Return Labor Day (the first Monday of September) for given year."""
    return get_nth_weekday_of_month_in_year(1, 0, 9, year)


def get_memorialday(year):
    """
    Return Memorial Day (the last Monday of May) for given year.

    In 1968, Congress changed its observance to the last Monday in May
    https://en.wikipedia.org/wiki/Memorial_Day
    """
    return get_last_weekday_of_month_in_year(0, 5, year)


def get_mlkday(year):
    """
    Return Martin Luther King's Day (the third Monday of January) for given year.

    https://en.wikipedia.org/wiki/Martin_Luther_King_Jr._Day
    """
    return get_nth_weekday_of_month_in_year(3, 0, 1, year)


def get_mothersday(year):
    """Return Mother's Day (the second Sunday of May) for given year."""
    return get_nth_weekday_of_month_in_year(2, 6, 5, year)


def get_presidentsday(year):
    """Return President's Day (the third Monday of February) for given year."""
    return get_nth_weekday_of_month_in_year(3, 0, 2, year)


def get_thanksgiving(year):
    """Return Thanksgiving (the fourth Thursday of November) for given year."""
    return get_nth_weekday_of_month_in_year(4, 3, 11, year)


def get_holidays(years):
    return {
        "columbusday": [get_columbusday(year) for year in years],
        "fathersday": [get_fathersday(year) for year in years],
        "laborday": [get_laborday(year) for year in years],
        "memorialday": [get_memorialday(year) for year in years],
        "mlkday": [get_mlkday(year) for year in years],
        "mothersday": [get_mothersday(year) for year in years],
        "presidentsday": [get_presidentsday(year) for year in years],
        "thanksgiving": [get_thanksgiving(year) for year in years],
    }
