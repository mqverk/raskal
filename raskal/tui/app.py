"""
Main TUI application for raskal.
"""
from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Header, Footer, Log, Static

class CrawlerLog(Log):
    """Widget to display crawler output."""
    pass

class SchismGraph(Static):
    """Widget to display the node graph."""
    pass

class RaskalApp(App):
    """Main application class."""

    CSS_PATH = "raskal.tcss"

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        yield Header()
        yield Horizontal(
            CrawlerLog(id="crawler-log"),
            SchismGraph(id="schism-graph"),
        )
        yield Footer()

    def on_mount(self) -> None:
        """Called when app starts."""
        # We can add initial data here if needed
        pass
