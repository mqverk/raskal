"""
Reddit crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class RedditCrawler(BaseCrawler):
    """Crawler for Reddit user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check Reddit for the username."""
        url = f"https://www.reddit.com/user/{self.username}/"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            # Reddit returns 200 for existing users, 404 for non-existing
            return {
                "platform": "Reddit",
                "username": self.username,
                "url": url,
                "exists": True
            }
        return None
