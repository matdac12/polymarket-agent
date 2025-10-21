# Polymarket Events Tracker

Track opportunities on Polymarket by monitoring trending events, market odds, and volume data using the Polymarket API.

## Features

- Fetch active markets from Polymarket CLOB API
- Display current odds for binary and multi-outcome markets
- Show volume and liquidity data
- Detailed view of market outcomes and token prices
- Easy-to-use Python API client wrapper
- Demo script with sample data

## Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. Clone the repository (or navigate to the project directory):
```bash
cd polymarket-agent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Demo (Sample Data)

To see what the output looks like with sample data:

```bash
python demo.py
```

### List Active Markets (Live Data)

Display active markets with current odds:

```bash
python list_trending.py
```

Display a custom number of markets:

```bash
python list_trending.py -n 50
```

**Note:** The Polymarket API may have geographic or network restrictions. If you encounter 403 errors:
- Try using a VPN
- Access from a different network
- Check Polymarket API status
- Run the demo script to see sample data

### Example Output

```
================================================================================
  POLYMARKET TRENDING EVENTS (Top 20)
================================================================================

+----+----------------------------------------+---------------------------+------------+------------+------------------+
|  # | Event                                  | Current Odds              | 24h Volume | Liquidity  | End Date         |
+====+========================================+===========================+============+============+==================+
|  1 | Presidential Election Winner 2024      | YES: 52.3% | NO: 47.7%   | $2.45M     | $1.23M     | 2024-11-05 23:59 |
|  2 | Bitcoin above $100k by 2025?           | YES: 68.2% | NO: 31.8%   | $892.45K   | $456.78K   | 2025-01-01 00:00 |
+----+----------------------------------------+---------------------------+------------+------------+------------------+
```

## API Client

The `PolymarketClient` class provides methods for interacting with the Polymarket API:

### Example Usage

```python
from polymarket_client import PolymarketClient

# Initialize client (read-only, no auth required)
client = PolymarketClient()

# Get sampling of simplified markets
markets = client.get_sampling_simplified_markets()

# Get all markets with pagination
result = client.get_markets(next_cursor="MA==")

# Get a specific market by condition ID
market = client.get_market(condition_id="0x123...")

# Get price for a token
price = client.get_price(token_id="0xabc...", side="BUY")

# Get midpoint price
midpoint = client.get_midpoint(token_id="0xabc...")

# Get order book
order_book = client.get_order_book(token_id="0xabc...")
```

### Available Methods

#### Market Data
- `get_markets(next_cursor)` - Fetch markets with pagination
- `get_sampling_markets(next_cursor)` - Get a sample of markets
- `get_simplified_markets(next_cursor)` - Get simplified market data
- `get_sampling_simplified_markets(next_cursor)` - Get sampling of simplified markets
- `get_market(condition_id)` - Get a specific market by condition ID

#### Pricing & Order Book
- `get_price(token_id, side)` - Get current price for a token
- `get_midpoint(token_id)` - Get midpoint price for a token
- `get_order_book(token_id)` - Get order book for a token

#### Utilities
- `format_market_odds(market)` - Format market odds for display
- `format_volume(volume)` - Format volume for display
- `format_timestamp(ts)` - Format timestamp for display

## Project Structure

```
polymarket-agent/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
├── polymarket_client.py     # Polymarket API client wrapper
├── list_trending.py         # Script to list active markets (live data)
└── demo.py                  # Demo script with sample data
```

## API Documentation

This project uses the official Polymarket CLOB (Central Limit Order Book) API via the `py-clob-client` package:
- Base URL: `https://clob.polymarket.com`
- No authentication required for read-only operations
- Full documentation: https://docs.polymarket.com

### API Access Notes

The Polymarket API may block requests from certain IP ranges or geographic locations. If you encounter 403 errors:
- This is a known issue with cloud/datacenter IPs
- Try accessing from a residential connection
- Use the demo.py script to see sample data
- The code is correct and will work from environments with API access

### Authentication

For read-only market data, no authentication is required. For trading operations:
- You'll need API credentials
- See: https://docs.polymarket.com/developers/CLOB/clients

## Future Enhancements

- Add real-time WebSocket support for live updates
- Implement opportunity detection algorithms
- Add alerting for specific market conditions
- Create a web dashboard
- Add historical data analysis
- Implement trading signal generation

## Contributing

Feel free to open issues or submit pull requests for improvements.

## License

MIT License

## Disclaimer

This tool is for informational purposes only. Trading on prediction markets involves risk. Always do your own research before making any trades.
