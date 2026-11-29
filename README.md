# Bitcoin power law data

Daily Bitcoin closing prices and a Python 3 script that verifies the published power-law trend and planning floor used by the [Bitcoin Observatory](https://btcpowerlaw.nl/).

The floor is `0.42 × trend`. It is a conservative planning worst case, not a guarantee that price will stay above it. Price has closed below the floor before. Read [how the model works](https://btcpowerlaw.nl/methodology/) and [what the floor means](https://btcpowerlaw.nl/floor/) before you plan on it.

## Contents

- `data/btc_daily_closes.csv`: every daily close from 18 July 2010 through 28 November 2026 (5,978 rows), the same series published at [btcpowerlaw.nl/datasets/btc_historical.json](https://btcpowerlaw.nl/datasets/btc_historical.json)
- `verify_powerlaw.py`: a standard-library-only Python 3 script

## Reproduce it

```bash
python3 verify_powerlaw.py
```

Expected output (as of 29 November 2026, matching [site-metrics.json](https://btcpowerlaw.nl/datasets/site-metrics.json)):

```
Bitcoin Observatory power-law verification
Dataset: btc_daily_closes.csv (2010-07-18 to 2026-11-28)
Formula: trend = 10^-16.493 * days^5.688  (days since 2009-01-03)
Floor:   0.42 * trend  (planning worst case, not a guarantee)

Daily closes:              5,978
Log-log R^2:               0.961
Days below floor:          237  (4.0%)
Days below floor since 2016: 26 of 3,985  (0.7%)
```

You can also download the JSON, the formula, and a live ledger of every close below the floor from [btcpowerlaw.nl/reproduce/](https://btcpowerlaw.nl/reproduce/).

## The model

Days are counted from the genesis block, 3 January 2009.

```
trend = 10^(-16.493) × days^5.688
floor = 0.42 × trend
```

The script reports the log-log R² of the published formula (it does not refit the line), the number of daily closes, and the share of days that closed strictly below the floor, overall and since 1 January 2016.

The trend line uses Giovanni Santostasi's published parameters. The Observatory's planning floor and the tests around it are documented here:

- [Bitcoin Observatory](https://btcpowerlaw.nl/)
- [Methodology](https://btcpowerlaw.nl/methodology/)
- [The floor](https://btcpowerlaw.nl/floor/)
- [Reproduce it](https://btcpowerlaw.nl/reproduce/)

## Credit

Compiled and maintained by Alexander Mooij ([@Johnnybitgood](https://x.com/Johnnybitgood)) for the Bitcoin Observatory.

## License

MIT. The price series is compiled from public exchange data (Bitstamp and others).
