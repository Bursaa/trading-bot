# tradingbot

Skrypt pobiera historyczne dane dzienne BTC/USDT i ETH/USDT z Binance, laczy
wybrane wolumeny i zapisuje wynik do `dane.csv`. Nie jest to kompletna
aplikacja do skladania zlecen.

## Wymagania i uruchomienie

Python 3 oraz pakiety `python-binance` i `pandas`:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install python-binance pandas
python main.py
```

Skrypt potrzebuje polaczenia z Binance. Sprawdz konfiguracje klienta API przed
uruchomieniem; nie uzywaj kluczy z uprawnieniami handlu. Plik wynikowy
`dane.csv` zostanie utworzony w tym katalogu. Projekt jest eksperymentalny,
a nie porada inwestycyjna.
