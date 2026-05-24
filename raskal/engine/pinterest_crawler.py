"""
Pinterest crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class PinterestCrawler(BaseCrawler):
    """Crawler for Pinterest user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check Pinterest for the username."""
        url = f"https://www.pinterest.com/{self.username}/"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            # Pinterest returns 200 for existing users
            return {
                "platform": "Pinterest",
                "username": self.username,
                "url": url,
                "exists": True
            }
        return None
