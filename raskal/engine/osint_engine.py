"""
OSINT Engine for managing crawlers and aggregating results.
"""
import asyncio
from typing import List, Dict
import httpx
from .github_crawler import GitHubCrawler
from .twitter_crawler import TwitterCrawler
from .instagram_crawler import InstagramCrawler
from .linkedin_crawler import LinkedInCrawler
from .reddit_crawler import RedditCrawler
from .facebook_crawler import FacebookCrawler
from .youtube_crawler import YouTubeCrawler
from .tiktok_crawler import TikTokCrawler
from .medium_crawler import MediumCrawler
from .dev_to_crawler import DevToCrawler
from .pinterest_crawler import PinterestCrawler
from .gitlab_crawler import GitLabCrawler
from .stackoverflow_crawler import StackOverflowCrawler
from .behance_crawler import BehanceCrawler

class OSIntEngine:
    """Engine to run multiple crawlers concurrently."""

    def __init__(self, crawlers: List):
        self.crawlers = crawlers

    async def run(self) -> List[Dict]:
        """Run all crawlers concurrently and return results."""
        tasks = [crawler.check() for crawler in self.crawlers]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Filter out exceptions and None results
        valid_results = []
        for result in results:
            if isinstance(result, Exception):
                # Log the exception or handle as needed
                continue
            if result is not None:
                valid_results.append(result)
        return valid_results

    @classmethod
    def create_default_engine(cls, username: str) -> "OSIntEngine":
        """Create an engine with a default set of crawlers."""
        # Create a shared HTTP client
        client = httpx.AsyncClient(
            headers={"User-Agent": "raskal/0.1.0 (OSINT Tool)"},
            follow_redirects=True,
            timeout=httpx.Timeout(10.0)
        )
        
        crawlers = [
            GitHubCrawler(username, client),
            TwitterCrawler(username, client),
            InstagramCrawler(username, client),
            LinkedInCrawler(username, client),
            RedditCrawler(username, client),
            FacebookCrawler(username, client),
            YouTubeCrawler(username, client),
            TikTokCrawler(username, client),
            MediumCrawler(username, client),
            DevToCrawler(username, client),
            PinterestCrawler(username, client),
            GitLabCrawler(username, client),
            StackOverflowCrawler(username, client),
            BehanceCrawler(username, client),
        ]
        return cls(crawlers)
