# mpy_heb_date: תאריך עברי ומועדים למיקרופייתון ולפייתון רגיל. מתוחזק על ידי sgbmzm: https://github.com/sgbmzm/mpy_heb_date
import time


###################################################################
       # גמטריה מספריית פיילוח לצורך שנה עברית באותיות
###################################################################

# https://github.com/simlist/pyluach/blob/master/src/pyluach/gematria.py

_GEMATRIOS = {
    1: 'א',
    2: 'ב',
    3: 'ג',
    4: 'ד',
    5: 'ה',
    6: 'ו',
    7: 'ז',
    8: 'ח',
    9: 'ט',
    10: 'י',
    20: 'כ',
    30: 'ל',
    40: 'מ',
    50: 'נ',
    60: 'ס',
    70: 'ע',
    80: 'פ',
    90: 'צ',
    100: 'ק',
    200: 'ר',
    300: 'ש',
    400: 'ת'
}


def _stringify_gematria(letters):
    """Insert geresh or gershayim symbols into gematria."""
    length = len(letters)
    if length > 1:
        return f'{letters[:-1]}״{letters[-1]}'
    if length == 1:
        return f'{letters}׳'
    return ''


def _get_letters(num):
    """Convert numbers under 1,000 into raw letters."""
    ones = num % 10
    tens = num % 100 - ones
    hundreds = num % 1000 - tens - ones
    four_hundreds = ''.join(['ת' for i in range(hundreds // 400)])
    ones = _GEMATRIOS.get(ones, '')
    tens = _GEMATRIOS.get(tens, '')
    hundreds = _GEMATRIOS.get(hundreds % 400, '')
    letters = f'{four_hundreds}{hundreds}{tens}{ones}'
    return letters.replace('יה', 'טו').replace('יו', 'טז')


def _num_to_str(num, thousands=False, withgershayim=True):
    """Return gematria string for number.

    Parameters
    ----------
    num : int
        The number to get the Hebrew letter representation
    thousands : bool, optional
        True if the hebrew returned should include a letter for the
        thousands place ie. 'ה׳' for five thousand.

    Returns
    -------
    str
        The Hebrew representation of the number.
    """
    letters = _get_letters(num)
    if withgershayim:
        letters = _stringify_gematria(letters)
    if thousands:
        thousand = _get_letters(num // 1000)
        if withgershayim:
            thousand = ''.join([thousand, '׳'])
        letters = ''.join([thousand, letters])
    return letters


###################################################################
                    # עד כאן גמטריה מספריית פיילוח
###################################################################

# מוציא את מספר היום בשבוע הנורמלי לפי סדר מתוך שעון המכשיר שמוגדר RTC
def get_normal_weekday(rtc_weekday):
    weekday_dict = {6:1,0:2,1:3,2:4,3:5,4:6,5:7}
    return weekday_dict.get(rtc_weekday)


def get_holiday_name(heb_day_int, heb_month_int, is_leap_year):
    """ מקבלת יום, חודש והאם השנה מעוברת, ומחזירה את שם החג אם מדובר בחג, אחרת מחזירה False """
    HOLIDAYS = {
        (1, 1): "ראש השנה",
        (2, 1): "שני של ראש השנה",
        (10, 1): "יום כיפור",
        (15, 1): "ראשון של סוכות",
        (22, 1): "שמיני עצרת",
        (15, 8 if is_leap_year else 7): "ראשון של פסח",
        (21, 8 if is_leap_year else 7): "שביעי של פסח",
        (6, 10 if is_leap_year else 9): "שבועות"  
    }
    return HOLIDAYS.get((heb_day_int, heb_month_int), False)

def get_lite_holiday_name(heb_day_int, heb_month_int, is_leap_year, is_kislev_29, weekday):
    """ מקבלת יום, חודש והאם השנה מעוברת, ומחזירה את שם החג הקל כלומר מדרבנן אם מדובר בחג קל, אחרת מחזירה False """
    
    #  שימו לב שהצומות יכולים להתאחר ליום ראשון אם הם חלים בשבת: צום גדליה, שבעה עשר בתמוז ותשעה באב
    # תענית אסתר שחלה בשבת מוקדמת ליום חמישי (יא אדר). עשרה בטבת לא חל בשבת, וכשהוא ביום שישי צמים בו
    # לכן חובה לתת את היום בשבוע (weekday: 0 ראשון ... 6 שבת), כדי שלא יוחזר צום בשבת שבה לא צמים
    # רק שם הצום זז ליום אחר. התאריך העברי עצמו לא משתנה
    
    LITE_HOLIDAYS = {

        (16, 1): "א דחול המועד סוכות",
        (17, 1): "ב דחול המועד סוכות",
        (18, 1): "ג דחול המועד סוכות",
        (19, 1): "ד דחול המועד סוכות",
        (20, 1): "ה דחול המועד סוכות",
        (21, 1): "הושענה רבא",
        (25, 3): "נר ראשון של חנוכה",
        (26, 3): "נר שני של חנוכה",
        (27, 3): "נר שלישי של חנוכה",
        (28, 3): "נר רביעי של חנוכה",
        (29, 3): "נר חמישי של חנוכה",
        (1, 4) if is_kislev_29 else (30, 3): "נר שישי של חנוכה",
        (2, 4) if is_kislev_29 else (1, 4): "נר שביעי של חנוכה",
        (3, 4) if is_kislev_29 else (2, 4): "נר שמיני של חנוכה",
        (14, 7) if is_leap_year else (14, 6): "פורים דפרזים",
        (15, 7) if is_leap_year else (15, 6): "פורים דמוקפין",
        (16, 8) if is_leap_year else (16, 7): "א דחול המועד פסח",
        (17, 8) if is_leap_year else (17, 7): "ב דחול המועד פסח",
        (18, 8) if is_leap_year else (18, 7): "ג דחול המועד פסח",
        (19, 8) if is_leap_year else (19, 7): "ד דחול המועד פסח",
        (20, 8) if is_leap_year else (20, 7): "ה דחול המועד פסח",
        (10, 4): "צום עשרה בטבת", 
    }
    if weekday not in range(7):
        raise ValueError("weekday חייב להיות 0 (ראשון) עד 6 (שבת)")
    name = LITE_HOLIDAYS.get((heb_day_int, heb_month_int), False)
    if name:
        return name

    adar = 7 if is_leap_year else 6 # תענית אסתר באדר ב בשנה מעוברת
    # (יום, חודש, שם, לאן זז כשחל בשבת: 1 נדחה ליום ראשון, -2 מוקדם ליום חמישי)
    FASTS = [
        (3, 1, "צום גדליה", 1),
        (13, adar, "תענית אסתר", -2),
        (17, 11 if is_leap_year else 10, "צום שבעה עשר בתמוז", 1),
        (9, 12 if is_leap_year else 11, "צום תשעה באב", 1),
    ]
    for day, month, fast_name, move in FASTS:
        if heb_month_int == month:
            if heb_day_int == day and weekday != 6:
                return fast_name
            # היום הוא היום שאליו זז הצום, והתאריך של הצום עצמו חל בשבת
            if heb_day_int == day + move and (weekday - move) % 7 == 6:
                return fast_name
    return False


# מילון לשמות החודשים בעברית
def heb_month_names(number, is_leap=False):
    d={
        1:"תשרי",
        2:"מרחשוון",
        3:"כסלו",
        4:"טבת",
        5:"שבט",
        6:"אדר" if not is_leap else "אדר-א",
        7:"ניסן" if not is_leap else "אדר-ב",
        8:"אייר" if not is_leap else "ניסן",
        9:"סיוון" if not is_leap else "אייר",
        10:"תמוז" if not is_leap else "סיוון",
        11:"אב" if not is_leap else "תמוז",
        12:"אלול" if not is_leap else "אב",
        13:"" if not is_leap else "אלול",}
    return d.get(number)

# מילון לשמות הימים בחודש בעברית
def heb_month_day_names(number):
    d={
        1:"א",
        2:"ב",
        3:"ג",
        4:"ד",
        5:"ה",
        6:"ו",
        7:"ז",
        8:"ח",
        9:"ט",
        10:"י",
        11:"יא",
        12:"יב",
        13:"יג",
        14:"יד",
        15:"טו",
        16:"טז",
        17:"יז",
        18:"יח",
        19:"יט",
        20:"כ",
        21:"כא",
        22:"כב",
        23:"כג",
        24:"כד",
        25:"כה",
        26:"כו",
        27:"כז",
        28:"כח",
        29:"כט",
        30:"ל",}
    return d.get(number)

# מילון לשמות הימים בשבוע בעברית
def heb_weekday_names(number):
    d={
        1:"ראשון",
        2:"שני",
        3:"שלישי",
        4:"רביעי",
        5:"חמישי",
        6:"שישי",
        7:"שבת",}
    return d.get(number)


# מילון למבני השנים האפשריים בלוח העברי לפי מספר ימי השנה נותן את מספר הימים שיש בכל חודש
def get_year_structure(year_length):
    
    # מבני השנים האפשריים
    structures = {
        353: [30, 29, 29, 29, 30, 29, 30, 29, 30, 29, 30, 29],
        354: [30, 29, 30, 29, 30, 29, 30, 29, 30, 29, 30, 29],
        355: [30, 30, 30, 29, 30, 29, 30, 29, 30, 29, 30, 29],
        383: [30, 29, 29, 29, 30, 30, 29, 30, 29, 30, 29, 30, 29],
        384: [30, 29, 30, 29, 30, 30, 29, 30, 29, 30, 29, 30, 29],
        385: [30, 30, 30, 29, 30, 30, 29, 30, 29, 30, 29, 30, 29]
    }
    return structures.get(year_length)

# פונקצייה נורא חשובה שמקבלת קלט של תאריך עברי שממנו רוצים להזיז ימים וקלט של כמה ימים רוצים להזיז וקלט מהו אורך השנה העברית
# ואז היא אומרת לאיזה תאריך הגענו. היא נבנתה רק על ידי צאט גיפיטי על בסיס נתונים שנתתי לו
def move_heb_date(start_day, start_month, year_length, days_to_move):
    # קבלת מבנה השנה
    year_structure = get_year_structure(year_length)
    if not year_structure:
        raise ValueError("אורך השנה לא תקין")

    # האם השנה מעוברת
    is_leap = year_length in [383, 384, 385]

    # חישוב היום החדש
    current_day = start_day
    current_month = start_month

    # הזזה קדימה או אחורה
    while days_to_move != 0:
        days_in_month = year_structure[current_month - 1]
        if days_to_move > 0:  # הזזה קדימה
            remaining_days_in_month = days_in_month - current_day
            if days_to_move <= remaining_days_in_month:
                current_day += days_to_move
                days_to_move = 0
            else:
                days_to_move -= (remaining_days_in_month + 1)
                current_day = 1
                current_month += 1
                if current_month > len(year_structure):  # מעבר לשנה הבאה
                    if days_to_move == 0:  # בדיוק ביום האחרון
                        current_month -= 1
                        current_day = year_structure[current_month - 1]
                    else:
                        raise ValueError("החישוב חרג מגבולות השנה")
        else:  # הזזה אחורה
            if abs(days_to_move) < current_day:
                current_day += days_to_move
                days_to_move = 0
            else:
                days_to_move += current_day
                current_month -= 1
                if current_month < 1:  # מעבר לשנה קודמת
                    raise ValueError("החישוב חרג מגבולות השנה")
                current_day = year_structure[current_month - 1]
                
    return current_day, current_month




# ======================================================================================
# ראש השנה לפי חשבון המולד והדחיות (כמו ב-luach_heshbon.py בתוכנת המחשב, באותם שמות ובקיצור)
# הכול במספרים שלמים, כי בבקר השברים העשרוניים לא מדויקים מספיק בשביל חלקים.
# (עד גרסה 0.5 של הספרייה הציבורית ראש השנה חושב לפי נוסחת גאוס. היא נשמרת ללימוד בבסיס, ב-cu_core/gauss.py)
# ======================================================================================

# חלקים: 1080 בשעה, 25920 ביממה. חודש ממוצע: 29 יום 12 שעות 793 חלקים = 29 יום ועוד 13753 חלקים.
# מולד בהר"ד: יום ב' 5 שעות 204 חלקים (השעות נספרות מ-6 בערב), כלומר 57444 חלקים מתחילת יום א'
CHALAKIM_BEYOM = 25920
CHODESH_BECHALAKIM_MEAL_29_YOM = 13753
MOLAD_BAHARAD_BECHALAKIM = 57444


# נוסחת לוינגר: כמה חודשים עברו ממולד בהר"ד עד מולד תשרי של השנה העברית
def nuschat_levinger(heb_year):
    return (235 * (heb_year - 1) + 1) // 19


# מספר השנה במחזור 19 השנים (0 שווה 19). השנים 3, 6, 8, 11, 14, 17, 19 מעוברות
def shana_bemachzor_19(heb_year):
    return heb_year % 19 or 19


# מולד תשרי: (מספר היום מתחילת הספירה, יום בשבוע 1-7 כשראשון = 1, שעה, חלקים).
# את הימים השלמים של החודשים (29 לכל חודש) סופרים לחוד, ורק את העודף בחלקים מחלקים ליממות, כדי שהמספרים יישארו קטנים
def molad_tishrei(heb_year):
    months = nuschat_levinger(heb_year)
    chalakim = MOLAD_BAHARAD_BECHALAKIM + months * CHODESH_BECHALAKIM_MEAL_29_YOM
    day = months * 29 + chalakim // CHALAKIM_BEYOM
    rest = chalakim % CHALAKIM_BEYOM
    return day, day % 7 or 7, rest // 1080, rest % 1080


# דחיות ראש השנה (כמו dechiot ב-luach_heshbon.py): מחזירה בכמה ימים ראש השנה נדחה מיום המולד
# יום אחד: לא אד"ו (מולד ביום א', ד', ו'), מולד זקן ביום ב', ובט"ו תקפ"ט ביום ב' בשנה פשוטה שהיא מוצאי מעוברת
# יומיים: מולד זקן ביום ג', ה' או שבת (נדחה ליום שאחריו, שהוא אד"ו), וגטר"ד ביום ג' בשנה פשוטה
def dechiot(yom, shaa, chelek, shana_bemachzor):
    if (yom in (1, 4, 6)) or (yom == 2 and shaa >= 18) or (shana_bemachzor in (4, 7, 9, 12, 15, 18, 1) and yom == 2 and (shaa, chelek) >= (15, 589)):
        return 1
    if (yom in (3, 5, 7) and shaa >= 18) or (shana_bemachzor not in (3, 6, 8, 11, 14, 17, 19) and yom == 3 and (shaa, chelek) >= (9, 204)):
        return 2
    return 0


# ההפרש בין מספור הימים של המולד למספור של _days (ימים מ-1.1.1970). נבדק: ראש השנה התשפ"ז = 12.9.2026
YEMEI_MOLAD_LE_1970 = 2092592


# ראש השנה של השנה העברית, כמספר יום מ-1.1.1970 (כמו _days)
def rosh_hashana_days(heb_year):
    day, yom, shaa, chelek = molad_tishrei(heb_year)
    return day + dechiot(yom, shaa, chelek, shana_bemachzor_19(heb_year)) - YEMEI_MOLAD_LE_1970


# מספר הימים מ-1.1.1970 עד התאריך הלועזי, במספר שלם. זהה ל-tz.days של השעון, ונמצא כאן כדי שהקובץ יעמוד לבד
# (גם כספרייה הציבורית mpy_heb_date). לא תלוי ב-time.mktime, ולכן גם לא בשעון הקיץ של המכשיר ולא במגבלת שנת 2000 של מיקרופייתון
def _days(y, m, d):
    if m <= 2:
        y -= 1
        m += 12
    return 365 * y + y // 4 - y // 100 + y // 400 + (153 * (m - 3) + 2) // 5 + d - 719469


# פונקצייה שמחשבת כמה ימים עברו מאז ראש השנה העברי ועד היום, מה אורך השנה, ומה השנה העברית.
# הימים נספרים במספרים שלמים (_days) ולא ב-time.mktime, שתלוי בשעון הקיץ של המכשיר ונותן במכשירים שונים סוגי מספרים שונים
def get_days_from_rosh_hashana(greg_year, greg_month, greg_day):
    today = _days(greg_year, greg_month, greg_day)
    # השנה העברית שמתחילה בסתיו של השנה הלועזית הזו. אם ראש השנה שלה עוד לא היה, סופרים מהשנה הקודמת
    heb_year = greg_year + 3761
    rosh_hashana = rosh_hashana_days(heb_year)
    if rosh_hashana > today:
        heb_year -= 1
        rosh_hashana = rosh_hashana_days(heb_year)
    next_rosh_hashana = rosh_hashana_days(heb_year + 1)
    return today - rosh_hashana, next_rosh_hashana - rosh_hashana, heb_year

# פונקצייה שמחזירה את התאריך העברי הנוכחי כסטרינג וגם את מספר השנה העברית כאינט בהתבסס על הפונקציות הקודמות
def get_heb_date_and_holiday_from_greg_date(greg_year, greg_month, greg_day):
    days_from_rosh_hashana, length_heb_year_in_days, heb_year_int = get_days_from_rosh_hashana(greg_year, greg_month, greg_day)
    rosh_hashana_day, rosh_hashana_month = 1,1
    heb_day_int, heb_month_int = move_heb_date(rosh_hashana_day, rosh_hashana_month, length_heb_year_in_days, days_from_rosh_hashana)
    
    # האם השנה מעוברת
    is_leap_year = length_heb_year_in_days in [383, 384, 385]

    # האם כסלו חסר כלומר שיש בו רק 29 ימים זה תלוי באורך השנה
    is_kislev_29 = length_heb_year_in_days in [353, 383]
    
    # חישוב שם החודש והיום בעברית
    heb_day_string = heb_month_day_names(heb_day_int)
    heb_month_string = heb_month_names(heb_month_int, is_leap_year)
    heb_year_string = _num_to_str(heb_year_int, thousands=True, withgershayim=False)   
    # יום של אות אחת מקבל גרש (ז'), ויום של שתי אותיות מקבל גרשיים לפני האות האחרונה (כ"ג).
    # הגרש והגרשיים הם התווים הרגילים ' ו-" (ולא ׳ ״ העבריים), כדי שיוצגו גם בגופן שאין בו סימנים עבריים
    if len(heb_day_string) == 1:
        heb_day_string = heb_day_string + "'"
    else:
        heb_day_string = heb_day_string[:-1] + '"' + heb_day_string[-1]
    heb_date_string = f"{heb_day_string} {heb_month_string} {heb_year_string}"
    
    tuple_heb_date = (heb_day_int, heb_month_int, heb_year_int)
    
    holiday_name = get_holiday_name(heb_day_int, heb_month_int, is_leap_year)
    
    weekday = (_days(greg_year, greg_month, greg_day) + 4) % 7 # 0 ראשון ... 6 שבת
    lite_holiday_name = get_lite_holiday_name(heb_day_int, heb_month_int, is_leap_year, is_kislev_29, weekday)

    is_rosh_chodesh = heb_day_int in [1,30]
    
    return heb_date_string, tuple_heb_date, holiday_name, lite_holiday_name, is_rosh_chodesh
    
# התאריך העברי באנגלית ובמספרים, למשל "7 Tevet 5787", למסך שאין בו גופן עברי.
# שם החודש באנגלית ולא מספר, כי למספרי החודשים העבריים אין מוסכמה אחת (מתשרי או מניסן, ובשנה מעוברת הם זזים)
def heb_month_names_en(number, is_leap=False):
    names = ["Tishrei", "Cheshvan", "Kislev", "Tevet", "Shevat"]
    names += ["Adar I", "Adar II"] if is_leap else ["Adar"]
    names += ["Nisan", "Iyar", "Sivan", "Tamuz", "Av", "Elul"]
    return names[number - 1] if 1 <= number <= len(names) else None

def get_heb_date_string_en(greg_year, greg_month, greg_day):
    _, (heb_day_int, heb_month_int, heb_year_int), _, _, _ = get_heb_date_and_holiday_from_greg_date(greg_year, greg_month, greg_day)
    _, length_heb_year_in_days, _ = get_days_from_rosh_hashana(greg_year, greg_month, greg_day)
    is_leap_year = length_heb_year_in_days in [383, 384, 385]
    return f"{heb_day_int} {heb_month_names_en(heb_month_int, is_leap_year)} {heb_year_int}"

# מחזיר תאריך עברי של היום הנוכחי כולל אפשרות ליום בשבוע
# english=True מחזיר את התאריך באנגלית ובמספרים (ראו get_heb_date_string_en), בלי היום בשבוע
def get_today_heb_date_string(heb_week_day = False, english = False):
    # הגדרת הזמן הנוכחי המקומי מחותמת זמן לזמן רגיל
    tm = time.localtime(time.time())
    if english:
        return get_heb_date_string_en(tm[0], tm[1], tm[2])
    year, month, day, rtc_week_day, hour, minute, second, micro_second = (tm[0], tm[1], tm[2], tm[6], tm[3], tm[4], tm[5], 0)
    if heb_week_day:
        normal_weekday = get_normal_weekday(rtc_week_day)
        hebrew_weekday = heb_weekday_names(normal_weekday)
    heb_date_string, _, _, _, _, = get_heb_date_and_holiday_from_greg_date(year, month, day)
    return f'{hebrew_weekday}, {heb_date_string}' if heb_week_day else heb_date_string
    
def get_if_greg_is_heb_holiday(greg_year, greg_month, greg_day):
    _, _, holiday_name, lite_holiday_name, is_rosh_chodesh = get_heb_date_and_holiday_from_greg_date(greg_year, greg_month, greg_day)
    return holiday_name

def get_is_today_heb_holiday():
    # לוקחים רק את שלושת הערכים הראשונים: במיקרופייתון localtime מחזיר 8 ערכים ובפייתון רגיל 9
    tm = time.localtime(time.time())
    return get_if_greg_is_heb_holiday(tm[0], tm[1], tm[2])
