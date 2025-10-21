"""
Polymarket API Client
Interfaces with the Polymarket CLOB API to fetch market and event data.
"""

import requests
from typing import Dict, List, Optional
from datetime import datetime
from py_clob_client.client import ClobClient


class PolymarketClient:
    """Client for interacting with the Polymarket API."""

    CLOB_HOST = "https://clob.polymarket.com"
    GAMMA_API_BASE = "https://gamma-api.polymarket.com"

    def __init__(self):
        # Initialize CLOB client for read-only operations
        self.clob_client = ClobClient(self.CLOB_HOST)

        # Session for direct API calls as fallback
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'application/json',
        })

    def get_markets(self, next_cursor: str = "") -> Dict:
        """
        Fetch markets from Polymarket CLOB.

        Args:
            next_cursor: Cursor for pagination

        Returns:
            Dictionary with markets data and pagination info
        """
        try:
            markets = self.clob_client.get_markets(next_cursor=next_cursor)
            return markets
        except Exception as e:
            print(f"Error fetching markets: {e}")
            return {"data": [], "next_cursor": ""}

    def get_sampling_markets(self, next_cursor: str = "MA==") -> List[Dict]:
        """
        Fetch a sample of markets.

        Args:
            next_cursor: Cursor for pagination

        Returns:
            List of market dictionaries
        """
        try:
            result = self.clob_client.get_sampling_markets(next_cursor=next_cursor)
            return result if isinstance(result, list) else []
        except Exception as e:
            print(f"Error fetching sampling markets: {e}")
            return []

    def get_simplified_markets(self, next_cursor: str = "MA==") -> List[Dict]:
        """
        Fetch simplified market data.

        Args:
            next_cursor: Cursor for pagination

        Returns:
            List of simplified market dictionaries
        """
        try:
            result = self.clob_client.get_simplified_markets(next_cursor=next_cursor)
            return result if isinstance(result, list) else []
        except Exception as e:
            print(f"Error fetching simplified markets: {e}")
            return []

    def get_sampling_simplified_markets(self, next_cursor: str = "MA==") -> List[Dict]:
        """
        Fetch sampling of simplified market data.

        Args:
            next_cursor: Cursor for pagination

        Returns:
            List of simplified market dictionaries
        """
        try:
            result = self.clob_client.get_sampling_simplified_markets(next_cursor=next_cursor)
            return result if isinstance(result, list) else []
        except Exception as e:
            print(f"Error fetching sampling simplified markets: {e}")
            return []

    def get_market(self, condition_id: str) -> Optional[Dict]:
        """
        Fetch a specific market by condition ID.

        Args:
            condition_id: The market condition ID

        Returns:
            Market dictionary or None
        """
        try:
            return self.clob_client.get_market(condition_id=condition_id)
        except Exception as e:
            print(f"Error fetching market {condition_id}: {e}")
            return None

    def get_order_book(self, token_id: str) -> Optional[Dict]:
        """
        Get order book for a specific token.

        Args:
            token_id: The token ID

        Returns:
            Order book dictionary or None
        """
        try:
            return self.clob_client.get_order_book(token_id=token_id)
        except Exception as e:
            print(f"Error fetching order book for {token_id}: {e}")
            return None

    def get_price(self, token_id: str, side: str = "BUY") -> Optional[float]:
        """
        Get current price for a token.

        Args:
            token_id: The token ID
            side: "BUY" or "SELL"

        Returns:
            Price as float or None
        """
        try:
            return self.clob_client.get_price(token_id=token_id, side=side)
        except Exception as e:
            print(f"Error fetching price for {token_id}: {e}")
            return None

    def get_midpoint(self, token_id: str) -> Optional[float]:
        """
        Get midpoint price for a token.

        Args:
            token_id: The token ID

        Returns:
            Midpoint price as float or None
        """
        try:
            return self.clob_client.get_midpoint(token_id=token_id)
        except Exception as e:
            print(f"Error fetching midpoint for {token_id}: {e}")
            return None

    @staticmethod
    def format_market_odds(market: Dict) -> str:
        """
        Format market odds for display.

        Args:
            market: Market dictionary

        Returns:
            Formatted odds string
        """
        try:
            # Try to get tokens from market
            tokens = market.get('tokens', [])

            if len(tokens) == 2:
                # Binary market
                token1 = tokens[0]
                token2 = tokens[1]

                # Get prices (convert to percentage)
                price1 = float(token1.get('price', 0)) * 100 if token1.get('price') else None
                price2 = float(token2.get('price', 0)) * 100 if token2.get('price') else None

                outcome1 = token1.get('outcome', 'YES')
                outcome2 = token2.get('outcome', 'NO')

                if price1 is not None and price2 is not None:
                    return f"{outcome1}: {price1:.1f}% | {outcome2}: {price2:.1f}%"
                elif price1 is not None:
                    return f"{outcome1}: {price1:.1f}%"

            elif len(tokens) > 2:
                # Multi-outcome market
                odds_parts = []
                for token in tokens[:3]:  # Show first 3 outcomes
                    outcome = token.get('outcome', 'Unknown')
                    price = float(token.get('price', 0)) * 100 if token.get('price') else 0
                    odds_parts.append(f"{outcome}: {price:.1f}%")

                if len(tokens) > 3:
                    odds_parts.append(f"... (+{len(tokens) - 3} more)")

                return " | ".join(odds_parts)

        except Exception as e:
            pass

        return "N/A"

    @staticmethod
    def format_volume(volume: Optional[float]) -> str:
        """
        Format volume for display.

        Args:
            volume: Volume value

        Returns:
            Formatted volume string
        """
        if volume is None or volume == 0:
            return "$0"

        if volume >= 1_000_000:
            return f"${volume / 1_000_000:.2f}M"
        elif volume >= 1_000:
            return f"${volume / 1_000:.2f}K"
        else:
            return f"${volume:.2f}"

    @staticmethod
    def format_timestamp(ts) -> str:
        """
        Format timestamp for display.

        Args:
            ts: Timestamp (string or int)

        Returns:
            Formatted timestamp string
        """
        try:
            if isinstance(ts, str):
                dt = datetime.fromisoformat(ts.replace('Z', '+00:00'))
            elif isinstance(ts, (int, float)):
                dt = datetime.fromtimestamp(ts)
            else:
                return "Unknown"

            return dt.strftime('%Y-%m-%d %H:%M')
        except:
            return str(ts)
