"""
Base crawler class for OSINT platform checks.
"""
import asyncio
from abc import ABC, abstractmethod
from typing import Dict, List, Optional
import httpx

class BaseCrawler(ABC):
    """Abstract base class for platform-specific crawlers."""

    def __init__(self, username: str, client: httpx.AsyncClient):
        self.username = username
        self.client = client

    @abstractmethod
    async def check(self) -> Optional[Dict]:
        """Check the platform for the username and return data if found."""
        pass

    async def _fetch(self, url: str) -> Optional[httpx.Response]:
        """Fetch a URL with error handling and timeout."""
        try:
            response = await self.client.get(url, timeout=10.0)
            return response
        except (httpx.TimeoutException, httpx.NetworkError):
            return None
