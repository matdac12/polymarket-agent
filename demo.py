#!/usr/bin/env python3
"""
Demo script showing sample Polymarket data
This demonstrates what the actual output would look like when API access is available.
"""

from tabulate import tabulate
from polymarket_client import PolymarketClient

# Sample market data (structure matches actual Polymarket API responses)
SAMPLE_MARKETS = [
    {
        "question": "Will Bitcoin reach $100,000 by end of 2025?",
        "condition_id": "0x1234567890abcdef",
        "tokens": [
            {"outcome": "YES", "price": 0.68, "token_id": "0xabc123"},
            {"outcome": "NO", "price": 0.32, "token_id": "0xdef456"}
        ],
        "volume": 2450000,
        "liquidity": 1230000,
        "end_date_iso": "2025-12-31T23:59:59Z"
    },
    {
        "question": "Will Trump win the 2024 Presidential Election?",
        "condition_id": "0xabcdef1234567890",
        "tokens": [
            {"outcome": "YES", "price": 0.523, "token_id": "0x111222"},
            {"outcome": "NO", "price": 0.477, "token_id": "0x333444"}
        ],
        "volume": 8920000,
        "liquidity": 4560000,
        "end_date_iso": "2024-11-05T23:59:59Z"
    },
    {
        "question": "Will Ethereum merge to Proof of Stake succeed in Q1 2025?",
        "condition_id": "0xfedcba0987654321",
        "tokens": [
            {"outcome": "YES", "price": 0.89, "token_id": "0x555666"},
            {"outcome": "NO", "price": 0.11, "token_id": "0x777888"}
        ],
        "volume": 450000,
        "liquidity": 890000,
        "end_date_iso": "2025-03-31T23:59:59Z"
    },
    {
        "question": "Will the Fed cut interest rates in January 2025?",
        "condition_id": "0x123abc456def789",
        "tokens": [
            {"outcome": "YES", "price": 0.42, "token_id": "0x999aaa"},
            {"outcome": "NO", "price": 0.58, "token_id": "0xbbbccc"}
        ],
        "volume": 1200000,
        "liquidity": 670000,
        "end_date_iso": "2025-02-01T00:00:00Z"
    },
    {
        "question": "Which team will win the Super Bowl 2025?",
        "condition_id": "0xmulti123456789",
        "tokens": [
            {"outcome": "Chiefs", "price": 0.25, "token_id": "0x001"},
            {"outcome": "49ers", "price": 0.22, "token_id": "0x002"},
            {"outcome": "Bills", "price": 0.18, "token_id": "0x003"},
            {"outcome": "Eagles", "price": 0.15, "token_id": "0x004"},
            {"outcome": "Other", "price": 0.20, "token_id": "0x005"}
        ],
        "volume": 3400000,
        "liquidity": 1800000,
        "end_date_iso": "2025-02-09T23:59:59Z"
    }
]


def main():
    """Display sample market data."""
    print("\n" + "="*100)
    print("  POLYMARKET DEMO - Sample Market Data")
    print("  (This shows what actual data looks like - API access required for live data)")
    print("="*100 + "\n")

    client = PolymarketClient()

    # Prepare table data
    table_data = []
    for i, market in enumerate(SAMPLE_MARKETS, 1):
        question = market['question']
        odds = client.format_market_odds(market)
        volume = client.format_volume(market['volume'])
        liquidity = client.format_volume(market['liquidity'])
        end_date = client.format_timestamp(market['end_date_iso'])

        # Truncate question if needed
        if len(question) > 70:
            question = question[:67] + "..."

        table_data.append([i, question, odds, volume, liquidity, end_date])

    # Display table
    headers = ["#", "Question", "Current Odds", "Volume", "Liquidity", "End Date"]
    print(tabulate(table_data, headers=headers, tablefmt="grid"))

    # Detailed view
    print("\n" + "="*100)
    print("  DETAILED VIEW - TOP 3 MARKETS")
    print("="*100 + "\n")

    for i, market in enumerate(SAMPLE_MARKETS[:3], 1):
        print(f"{i}. {market['question']}")
        print(f"   Condition ID: {market['condition_id']}")
        print(f"   Current Odds: {client.format_market_odds(market)}")
        print(f"   Volume: {client.format_volume(market['volume'])}")
        print(f"   Liquidity: {client.format_volume(market['liquidity'])}")
        print(f"   End Date: {client.format_timestamp(market['end_date_iso'])}")

        tokens = market['tokens']
        print(f"   Outcomes ({len(tokens)}):")
        for j, token in enumerate(tokens, 1):
            outcome = token['outcome']
            price_pct = float(token['price']) * 100
            token_id = token['token_id']
            print(f"      {j}. {outcome}: {price_pct:.1f}% (Token: {token_id})")
        print()

    print("\nNote: This is SAMPLE data for demonstration.")
    print("To get live data, run: python list_trending.py")
    print("(Requires network access to Polymarket API)")


if __name__ == "__main__":
    main()
