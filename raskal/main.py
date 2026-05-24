#!/usr/bin/env python3
"""
raskal: A highly advanced, terminal-native OSINT panopticon.
"""
import asyncio
from raskal.tui.app import RaskalApp

def main() -> None:
    """Entry point for the application."""
    app = RaskalApp()
    app.run()

if __name__ == "__main__":
    main()
