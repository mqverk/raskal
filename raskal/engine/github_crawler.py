"""
GitHub crawler for OSINT.
"""
from .base_crawler import BaseCrawler
from typing import Optional, Dict

class GitHubCrawler(BaseCrawler):
    """Crawler for GitHub user profiles."""

    async def check(self) -> Optional[Dict]:
        """Check GitHub for the username."""
        url = f"https://api.github.com/users/{self.username}"
        response = await self._fetch(url)
        if response and response.status_code == 200:
            data = response.json()
            return {
                "platform": "GitHub",
                "username": self.username,
                "url": data.get("html_url"),
                "name": data.get("name"),
                "email": data.get("email"),
                "company": data.get("company"),
                "blog": data.get("blog"),
                "public_repos": data.get("public_repos"),
                "followers": data.get("followers"),
                "following": data.get("following"),
            }
        return None
