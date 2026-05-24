"""
TikTok crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class TikTokCrawler(BaseCrawler):
    """Crawler for TikTok user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check TikTok for the username."""
        url = f"https://www.tiktok.com/@{self.username}"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            # TikTok returns 200 for existing users, but might return 200 for other pages too
            # For now, we rely on status code
            return {
                "platform": "TikTok",
                "username": self.username,
                "url": url,
                "exists": True
            }
        return None
