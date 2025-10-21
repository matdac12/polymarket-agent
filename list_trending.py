#!/usr/bin/env python3
"""
List Trending Polymarket Markets
Displays active markets with current odds and volume data.
"""

import sys
import json
from datetime import datetime
from tabulate import tabulate
from polymarket_client import PolymarketClient


def display_markets(limit: int = 20):
    """
    Fetch and display Polymarket markets.

    Args:
        limit: Number of markets to display
    """
    print(f"\n{'='*100}")
    print(f"  POLYMARKET ACTIVE MARKETS (Limit: {limit})")
    print(f"{'='*100}\n")

    client = PolymarketClient()

    try:
        print("Fetching markets from Polymarket...")

        # Try to get simplified markets first (more efficient)
        markets = client.get_sampling_simplified_markets()

        if not markets:
            # Fallback to sampling markets
            print("Trying sampling markets...")
            markets = client.get_sampling_markets()

        if not markets:
            # Fallback to regular markets
            print("Trying regular markets...")
            result = client.get_markets()
            markets = result.get('data', [])[:limit] if isinstance(result, dict) else []

        if not markets:
            print("No markets found. This might be due to API access restrictions.")
            print("\nNote: The Polymarket API may have geographic or network restrictions.")
            print("If you're experiencing issues, you may need to:")
            print("  1. Use a VPN")
            print("  2. Access from a different network")
            print("  3. Contact Polymarket for API access")
            return

        print(f"Found {len(markets)} markets\n")

        # Prepare data for table
        table_data = []

        for i, market in enumerate(markets[:limit], 1):
            # Extract market data
            question = market.get('question', market.get('description', 'Unknown'))
            condition_id = market.get('condition_id', market.get('conditionId', 'N/A'))

            # Get odds
            odds = client.format_market_odds(market)

            # Get volume and liquidity
            volume = client.format_volume(market.get('volume', 0))
            liquidity = client.format_volume(market.get('liquidity', 0))

            # Get end date
            end_date = market.get('end_date_iso', market.get('endDate'))
            if end_date:
                end_date = client.format_timestamp(end_date)
            else:
                end_date = "Unknown"

            # Truncate question if too long
            if len(question) > 70:
                question = question[:67] + "..."

            table_data.append([
                i,
                question,
                odds,
                volume,
                liquidity,
                end_date
            ])

        # Display table
        headers = ["#", "Question", "Current Odds", "Volume", "Liquidity", "End Date"]
        print(tabulate(table_data, headers=headers, tablefmt="grid"))

        # Display detailed view of top 3
        print(f"\n{'='*100}")
        print("  DETAILED VIEW - TOP 3 MARKETS")
        print(f"{'='*100}\n")

        for i, market in enumerate(markets[:3], 1):
            question = market.get('question', market.get('description', 'Unknown'))
            print(f"{i}. {question}")

            condition_id = market.get('condition_id', market.get('conditionId'))
            if condition_id:
                print(f"   Condition ID: {condition_id}")

            print(f"   Current Odds: {client.format_market_odds(market)}")
            print(f"   Volume: {client.format_volume(market.get('volume', 0))}")
            print(f"   Liquidity: {client.format_volume(market.get('liquidity', 0))}")

            end_date = market.get('end_date_iso', market.get('endDate'))
            if end_date:
                print(f"   End Date: {client.format_timestamp(end_date)}")

            # Try to get market maker address
            market_maker = market.get('market_maker_address')
            if market_maker:
                print(f"   Market Maker: {market_maker[:10]}...{market_maker[-8:]}")

            # Display tokens if available
            tokens = market.get('tokens', [])
            if tokens:
                print(f"   Outcomes ({len(tokens)}):")
                for j, token in enumerate(tokens, 1):
                    outcome = token.get('outcome', f'Option {j}')
                    token_id = token.get('token_id', 'N/A')
                    price = token.get('price')
                    if price:
                        price_pct = float(price) * 100
                        print(f"      {j}. {outcome}: {price_pct:.1f}% (Token: {token_id[:10]}...)")
                    else:
                        print(f"      {j}. {outcome} (Token: {token_id[:10]}...)")

            print()

        print("Note: For trading, you'll need to authenticate with the API.")
        print("Visit https://docs.polymarket.com for more information.")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="List Polymarket markets with current odds"
    )
    parser.add_argument(
        "-n", "--number",
        type=int,
        default=20,
        help="Number of markets to display (default: 20, max: 100)"
    )

    args = parser.parse_args()

    display_markets(limit=min(args.number, 100))


if __name__ == "__main__":
    main()
