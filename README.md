# MarketPulse — Automated Market Intelligence

MarketPulse is a portfolio project demonstrating data ingestion, scheduled automation, algorithmic analysis, Java programming and interactive JavaScript visualisation.

## Features
- Daily market snapshots collected from the public CoinGecko API.
- GitHub Actions workflow scheduled for 05:15 UTC, with manual workflow dispatch.
- Responsive dashboard with asset cards and historical price charts.
- Simple moving average (SMA) and relative strength index (RSI) indicators in JavaScript.
- Separate Java 17/Maven module implementing SMA and RSI, with JUnit tests.
- Transparent source attribution and educational-only signal labels.

## Tech stack
HTML5 · CSS3 · JavaScript · Chart.js · Python 3 · Java 17 · Maven · GitHub Actions · CoinGecko API

## Run locally
1. Clone this repository.
2. Start a local web server from the repository root, for example: `python -m http.server 8000`.
3. Open `http://localhost:8000`.
4. To refresh data manually, run `python scripts/update_market_data.py`.
5. To run Java tests, install Java 17 and Maven, then run `cd algorithms && mvn test`.

The first dashboard snapshot is populated when the data script or scheduled workflow completes successfully. CoinGecko may enforce public API rate limits; a Demo API key can optionally be added as the GitHub Actions secret `COINGECKO_DEMO_API_KEY`.

## Algorithms
- **SMA:** arithmetic mean of the most recent N closing prices.
- **RSI:** momentum oscillator derived from average gains and losses over a configurable period.

## Data and limitations
Market data is provided by CoinGecko and is subject to its availability, rate limits and terms. The scheduled workflow refreshes the committed JSON snapshot once per day. This is not a real-time trading system, financial product, or investment recommendation. Signals are educational and should not be used as instructions to buy or sell assets.

## Roadmap
- Add additional asset classes and configurable watchlists.
- Add historical backtesting with transaction costs and drawdown metrics.
- Add automated tests for the ingestion pipeline and frontend calculations.
- Add a Spring Boot API and persistent database when the project scope expands.

---
Built by Lindelo · GitHub: [@Lindelo24kuhle](https://github.com/Lindelo24kuhle)