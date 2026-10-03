# Codice fiscale validator

Verify the check character of an Italian codice fiscale and read the birth date and sex out of it.

## Why this exists

An Italian onboarding form will usually ask for the codice fiscale, and it is easy to mistype. The last character is a checksum over the other fifteen, and the middle of the code encodes the birth date and sex, so you can validate it and cross-check it against the date of birth the person entered, with no lookup.

## Example

```python
from codice_fiscale import validate_codice_fiscale

result = validate_codice_fiscale('RSSMRA85T10A562S')
print(result)
```

Result:

```json
{
  "valid": true,
  "reason": null,
  "birth_year_2": 85,
  "birth_month": 12,
  "birth_day": 10,
  "sex": "M",
  "place_code": "A562"
}
```

Or from the command line:

```bash
python -m codice_fiscale 'RSSMRA85T10A562S'
```

## Quick start

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd codice-fiscale-validator-python
python -m unittest discover -s tests
```

## API

- `control_char(first15)`
- `validate_codice_fiscale(code)`

## Under the hood

- Requires 16 letters and digits in the standard pattern.
- Computes the control character from the odd-position and even-position value tables, modulo 26.
- Reads the year (two digits), the month letter (ABCDEHLMPRST) and the day. A day above 40 means female and is reduced by 40.
- Returns the cadastral place code (a letter and three digits) as is.

## Before you rely on it

- The century is not encoded, so only the two-digit year is returned.
- Codes where digits were replaced by letters to resolve duplicates (omocodia) are not decoded.
- The place code is not looked up.

## Tests

The shared test cases live in `tests/cases.json` and run with plain `python -m unittest discover -s tests`. The same cases are used by the Python, Node and browser versions of this tool, so the three stay in step.

## When you outgrow this

When a number has to be tied to a real document and a real person, FaceOnLive's ID document recognition and liveness SDKs cover the card and the selfie.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## License

MIT, see [LICENSE](LICENSE).
