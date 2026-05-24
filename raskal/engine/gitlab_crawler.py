"""
GitLab crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class GitLabCrawler(BaseCrawler):
    """Crawler for GitLab user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check GitLab for the username."""
        url = f"https://gitlab.com/{self.username}"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            # GitLab returns 200 for existing users
            return {
                "platform": "GitLab",
                "username": self.username,
                "url": url,
                "exists": True
            }
        return None
