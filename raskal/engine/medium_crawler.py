"""
Medium crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class MediumCrawler(BaseCrawler):
    """Crawler for Medium user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check Medium for the username."""
        url = f"https://medium.com/@{self.username}"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            # Medium returns 200 for existing users, but might return 200 for other pages too
            # For now, we rely on status code
            return {
                "platform": "Medium",
                "username": self.username,
                "url": url,
                "exists": True
            }
        return None
