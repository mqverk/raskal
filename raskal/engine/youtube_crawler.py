"""
YouTube crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class YouTubeCrawler(BaseCrawler):
    """Crawler for YouTube user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check YouTube for the username."""
        url = f"https://www.youtube.com/@{self.username}"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            # YouTube returns 200 for existing channels, but might return 200 for other pages too
            # For now, we rely on status code
            return {
                "platform": "YouTube",
                "username": self.username,
                "url": url,
                "exists": True
            }
        return None
