"""
StackOverflow crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class StackOverflowCrawler(BaseCrawler):
    """Crawler for StackOverflow user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check StackOverflow for the username."""
        url = f"https://stackoverflow.com/users/{self.username}"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            # StackOverflow returns 200 for existing users, but we should check if it's a user profile
            # For simplicity, we'll assume 200 means profile exists
            return {
                "platform": "StackOverflow",
                "username": self.username,
                "url": url,
                "exists": True
            }
        return None
