"""
LinkedIn crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class LinkedInCrawler(BaseCrawler):
    """Crawler for LinkedIn user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check LinkedIn for the username."""
        url = f"https://www.linkedin.com/in/{self.username}/"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            # LinkedIn returns 200 for valid profiles, 404 for invalid
            # However, LinkedIn often serves login walls, so this might not be reliable
            # For now, we rely on status code
            return {
                "platform": "LinkedIn",
                "username": self.username,
                "url": url,
                "exists": True
            }
        return None
