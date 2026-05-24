"""
Instagram crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class InstagramCrawler(BaseCrawler):
    """Crawler for Instagram user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check Instagram for the username."""
        url = f"https://www.instagram.com/{self.username}/"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            # Note: Instagram returns 200 even for non-existent users? 
            # We'll have to check the content for signs of existence.
            # For now, we rely on status code and assume 200 means exists.
            return {
                "platform": "Instagram",
                "username": self.username,
                "url": url,
                "exists": True
            }
        return None
