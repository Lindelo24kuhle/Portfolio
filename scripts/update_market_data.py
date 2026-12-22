#!/usr/bin/env python3
"""Fetch a daily public market snapshot from CoinGecko and save it as JSON."""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "market.json"
COINS = ["bitcoin", "ethereum", "solana", "binancecoin", "ripple", "cardano", "dogecoin", "avalanche-2"]
VS = "usd"
BASE = "https://api.coingecko.com/api/v3"
HEADERS = {"User-Agent": "MarketPulse-Portfolio/1.0", "Accept": "application/json"}
API_KEY = os.getenv("COINGECKO_DEMO_API_KEY")
if API_KEY:
    HEADERS["x-cg-demo-api-key"] = API_KEY

def get_json(url):
    request = urllib.request.Request(url, headers=HEADERS)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.loads(response.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt == 2:
                raise
            print(f"Request failed ({exc}); retrying…")
            time.sleep(3 * (attempt + 1))

def main():
    ids = ",".join(COINS)
    markets_url = f"{BASE}/coins/markets?vs_currency={VS}&ids={urllib.parse.quote(ids)}&order=market_cap_desc&per_page=20&page=1&sparkline=false&price_change_percentage=24h"
    global_url = f"{BASE}/global"
    markets = get_json(markets_url)
    global_data = get_json(global_url)["data"]
    assets = []
    for coin in markets:
        history_url = f"{BASE}/coins/{coin['id']}/market_chart?vs_currency={VS}&days=30&interval=daily"
        history = get_json(history_url).get("prices", [])
        assets.append({
            "id": coin["id"], "name": coin["name"], "symbol": coin["symbol"],
            "price_usd": coin.get("current_price") or 0,
            "market_cap_usd": coin.get("market_cap") or 0,
            "volume_24h_usd": coin.get("total_volume") or 0,
            "change_24h": coin.get("price_change_percentage_24h") or 0,
            "history_dates": [datetime.fromtimestamp(point[0] / 1000, timezone.utc).strftime("%d %b") for point in history],
            "history": [point[1] for point in history],
        })
        time.sleep(1)
    payload = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "source": "CoinGecko public API",
        "global_market_cap_usd": global_data.get("total_market_cap", {}).get("usd", 0),
        "global_market_cap_change_24h": global_data.get("market_cap_change_percentage_24h_usd", 0),
        "assets": assets,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Saved {len(assets)} assets to {OUT}")

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Market data update failed: {error}", file=sys.stderr)
        raise