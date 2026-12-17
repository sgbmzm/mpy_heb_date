# mpy_heb_date

Hebrew (Jewish) calendar date and holidays for **MicroPython** and regular (CPython) Python.
A single pure-Python file, no dependencies.

- Converts a Gregorian date to a Hebrew date (day, month, year), as numbers and as a Hebrew string.
- Tells whether the date is a holiday, a rabbinic holiday / fast / Chanukah / Chol Hamoed, or Rosh Chodesh.
- Calculation is based on Gauss's formula for Passover.

**Supported range:** Gregorian dates from 1583 up to Rosh Hashana of 2299 (26 September 2299).
Every day in this range was checked against [pyluach](https://github.com/simlist/pyluach), with no differences.

The calculation uses whole-day arithmetic only (no `time.mktime`), so it does not depend on the device's
daylight-saving setting, and it is not limited by MicroPython's year-2000 epoch.

## 1 Installation

Download the file **mpy_heb_date.py** and copy it to your board.

On networked platforms it may alternatively be installed with
[mip](https://docs.micropython.org/en/latest/reference/packages.html):
```py
import mip
mip.install("github:sgbmzm/mpy_heb_date/package.json", target="/")
```

## 2 Usage

Any Gregorian date:
```py
import mpy_heb_date

heb_date_string, tuple_heb_date, holiday_name, lite_holiday_name, is_rosh_chodesh = \
    mpy_heb_date.get_heb_date_and_holiday_from_greg_date(2026, 12, 6)

print(heb_date_string)    # Hebrew date string
print(tuple_heb_date)     # (day, month, year); month 1 = Tishrei
print(holiday_name)       # Torah holiday name, or False
print(lite_holiday_name)  # Chol Hamoed / Chanukah / Purim / fast name, or False
print(is_rosh_chodesh)    # True / False
```

Today's date, from the device clock:
```py
print(mpy_heb_date.get_today_heb_date_string())                  # date only
print(mpy_heb_date.get_today_heb_date_string(heb_week_day=True)) # with day of the week
print(mpy_heb_date.get_is_today_heb_holiday())                   # holiday name or False
```

There are more useful functions; see **mpy_heb_date.py**.

**Note:** the "today" functions use the board's clock. If the clock is not set, the Hebrew date will be wrong
(but there is no error). Set the clock first, for example:
```py
import machine
machine.RTC().datetime((2026, 12, 17, 3, 10, 59, 0, 0))  # (year, month, day, weekday, hour, minute, second, subsecond)
```

Fasts that are postponed or moved earlier because of Shabbat are not handled yet.

## Credits

The gematria (Hebrew numerals) code is taken from [pyluach](https://github.com/simlist/pyluach) (MIT).

**NOTE: I don't commit to addressing problems because I don't have enough time.**
