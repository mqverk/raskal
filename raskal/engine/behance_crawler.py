"""
Behance crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class BehanceCrawler(BaseCrawler):
    """Crawler for Behance user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check Behance for the username."""
        url = f"https://www.behance.net/{self.username}"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            # Behance returns 200 for existing users
            return {
                "platform": "Behance",
                "username": self.username,
                "url": url,
                "exists": True
            }
        return None
