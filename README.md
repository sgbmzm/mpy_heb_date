# mpy_heb_date

Hebrew (Jewish) calendar date and holidays for **MicroPython** and regular (CPython) Python.
A single pure-Python file, no dependencies.

- Converts a Gregorian date to a Hebrew date (day, month, year), as numbers and as a Hebrew string.
- Tells whether the date is a holiday, a rabbinic holiday / fast / Chanukah / Chol Hamoed, or Rosh Chodesh.
- Calculation: the molad (new moon) of Tishrei and the Rosh Hashana postponements (dechiyot), in integer arithmetic only.
  Versions up to 0.5 used Gauss's formula for Passover ([version 0.5](https://github.com/sgbmzm/mpy_heb_date/tree/13b9111)).

**Supported range:** Gregorian years 1 to 9999 (the proleptic Gregorian calendar for dates before 1582).

**Checked against [pyluach](https://github.com/simlist/pyluach):**
- Every day from 1583 to 2399, and every 7th day from year 2 to 9998: the Hebrew date (day, month, year), the English month names,
  fast days (including Taanit Esther moved to Thursday and fasts postponed from Shabbat to Sunday), holidays, Chol Hamoed, Chanukah and Purim. No differences.
- It was also run in MicroPython 1.22 (unix port): every day from 1990 to 2039 gives exactly the same result as in CPython.

Holiday names follow the Land of Israel (one day of Yom Tov). Tu Bishvat and Lag Baomer are not included.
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
`get_lite_holiday_name()` needs the day of the week (0 = Sunday ... 6 = Shabbat), because fasts move when they fall on Shabbat.
`get_heb_date_and_holiday_from_greg_date()` passes it for you.

## 3 Displays without a Hebrew font

The Hebrew strings are UTF-8. They print fine in a terminal (Thonny, mpremote), but MicroPython's built-in
`framebuf` font has Latin characters only, so Hebrew letters will not appear on a small display.

**Option A: English and numbers (no font needed)**
```py
print(mpy_heb_date.get_heb_date_string_en(2026, 12, 17))   # 7 Tevet 5787
print(mpy_heb_date.get_today_heb_date_string(english=True)) # today, e.g. 29 Adar I 5787
```
Month names: Tishrei, Cheshvan, Kislev, Tevet, Shevat, Adar (in a leap year Adar I and Adar II),
Nisan, Iyar, Sivan, Tamuz, Av, Elul.

The numbers alone are also available in `tuple_heb_date` = (day, month, year).
Month numbers start from Tishrei (1 = Tishrei). In a leap year there are 13 months:
6 = Adar I, 7 = Adar II, and every month after them moves up by one (Nisan = 8 ... Elul = 13).
For this reason, a month name is clearer than a month number.

**Option B: a Hebrew font**
Convert a Hebrew TTF font to a MicroPython font file with only the letters you need, for example with
[font_to_py](https://github.com/peterhinch/micropython-font-to-py) (for `framebuf` displays) or the font converter
of the [st7789_mpy](https://github.com/russhughes/st7789_mpy) driver. Free Hebrew fonts: the
[Culmus](https://culmus.sourceforge.io/) project (GPL).
Displays draw left to right, so reverse the Hebrew text before drawing it (keep numbers in their normal order).

**Note:** the "today" functions use the board's clock. If the clock is not set, the Hebrew date will be wrong
(but there is no error). Set the clock first, for example:
```py
import machine
machine.RTC().datetime((2026, 12, 17, 3, 10, 59, 0, 0))  # (year, month, day, weekday, hour, minute, second, subsecond)
```

When a fast falls on Shabbat, only the fast moves to another day; the Hebrew date itself is unchanged.

## Credits

The gematria (Hebrew numerals) code is taken from [pyluach](https://github.com/simlist/pyluach) (MIT).

**NOTE: I don't commit to addressing problems because I don't have enough time.**
