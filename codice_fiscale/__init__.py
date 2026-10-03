"""Italian codice fiscale validation."""
import re

__all__ = ["control_char", "validate_codice_fiscale"]

_ODD = {"0": 1, "1": 0, "2": 5, "3": 7, "4": 9, "5": 13, "6": 15, "7": 17, "8": 19, "9": 21,
        "A": 1, "B": 0, "C": 5, "D": 7, "E": 9, "F": 13, "G": 15, "H": 17, "I": 19, "J": 21,
        "K": 2, "L": 4, "M": 18, "N": 20, "O": 11, "P": 3, "Q": 6, "R": 8, "S": 12, "T": 14,
        "U": 16, "V": 10, "W": 22, "X": 25, "Y": 24, "Z": 23}
_MONTHS = "ABCDEHLMPRST"


def _even(ch):
    return int(ch) if ch.isdigit() else ord(ch) - 65


def control_char(first15):
    total = 0
    for i, ch in enumerate(first15):
        total += _ODD[ch] if i % 2 == 0 else _even(ch)
    return chr(65 + total % 26)


def validate_codice_fiscale(code):
    s = re.sub(r"\s", "", code).upper()
    if not re.fullmatch(r"[A-Z]{6}\d{2}[A-Z]\d{2}[A-Z]\d{3}[A-Z]", s):
        return {"valid": False, "reason": "does not match the 16 character pattern"}
    expected = control_char(s[:15])
    month_ch = s[8]
    if month_ch not in _MONTHS:
        return {"valid": False, "reason": "month letter is not one of ABCDEHLMPRST"}
    day = int(s[9:11])
    sex = "F" if day > 40 else "M"
    day = day - 40 if day > 40 else day
    if not 1 <= day <= 31:
        return {"valid": False, "reason": "day of birth is out of range"}
    if s[15] != expected:
        return {"valid": False, "expected_check": expected, "reason": "check character does not match"}
    return {"valid": True, "reason": None, "birth_year_2": int(s[6:8]), "birth_month": _MONTHS.index(month_ch) + 1,
            "birth_day": day, "sex": sex, "place_code": s[11:15]}
