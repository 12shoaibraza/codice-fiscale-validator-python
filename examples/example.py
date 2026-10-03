import pathlib
import sys

# lets `python examples/example.py` run from a fresh clone, no install needed
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from codice_fiscale import validate_codice_fiscale

result = validate_codice_fiscale('RSSMRA85T10A562S')
print(result)
