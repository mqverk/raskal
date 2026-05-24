"""
Dev.to crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class DevToCrawler(BaseCrawler):
    """Crawler for Dev.to user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check Dev.to for the username."""
        url = f"https://dev.to/{self.username}"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            # Dev.to returns 200 for existing users
            return {
                "platform": "Dev.to",
                "username": self.username,
                "url": url,
                "exists": True
            }
        return None
