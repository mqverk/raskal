"""
Main TUI application for raskal.
"""
import asyncio
from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Header, Footer, Log, Static, Input, Label
from textual.events import Key
from raskal.engine.osint_engine import OSIntEngine

class CrawlerLog(Log):
    """Widget to display crawler output."""
    
    def write_line(self, message: str, style: str = "default") -> None:
        """Write a line to the log with optional styling."""
        if style == "error":
            self.write(f"[ERROR] {message}")
        elif style == "warning":
            self.write(f"[WARN] {message}")
        elif style == "success":
            self.write(f"[OK] {message}")
        else:
            self.write(message)

class SchismGraph(Static):
    """Widget to display the node graph."""
    
    def update_graph(self, data: list) -> None:
        """Update the graph with new data."""
        # For now, just display simple text representation
        graph_text = "OSINT Schism Graph\n"
        graph_text += "=" * 40 + "\n"
        for item in data:
            platform = item.get("platform", "Unknown")
            username = item.get("username", "Unknown")
            url = item.get("url", "No URL")
            graph_text += f"{platform}: {username}\n"
            graph_text += f"  URL: {url}\n"
            if item.get("name"):
                graph_text += f"  Name: {item['name']}\n"
            if item.get("email"):
                graph_text += f"  Email: {item['email']}\n"
            if item.get("company"):
                graph_text += f"  Company: {item['company']}\n"
            graph_text += "\n"
        self.update(graph_text)

class RaskalApp(App):
    """Main application class."""

    CSS_PATH = "raskal.tcss"
    
    def __init__(self):
        super().__init__()
        self.target_username = ""
        self.engine = None

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        yield Header()
        yield Horizontal(
            CrawlerLog(id="crawler-log"),
            SchismGraph(id="schism-graph"),
        )
        yield Footer()
        yield Label("Enter target username or email:", id="prompt-label")
        yield Input(placeholder="username or email...", id="target-input")

    async def on_mount(self) -> None:
        """Called when app starts."""
        # Set focus to input
        self.query_one("#target-input", Input).focus()
        
    async def on_input_submitted(self, event: Input.Submitted) -> None:
        """Handle input submission."""
        self.target_username = event.value.strip()
        if not self.target_username:
            return
            
        # Clear input and show we're starting
        log = self.query_one("#crawler-log", CrawlerLog)
        log.clear()
        log.write_line(f"Starting OSINT scan for: {self.target_username}", "success")
        
        # Disable input while scanning
        self.query_one("#target-input", Input).disabled = True
        
        # Create and run the OSINT engine
        self.engine = OSIntEngine.create_default_engine(self.target_username)
        results = await self.engine.run()
        
        # Display results
        for result in results:
            platform = result.get("platform", "Unknown")
            username = result.get("username", "Unknown")
            log.write_line(f"Found {platform} profile: {username}", "success")
            
        # Update the graph
        graph = self.query_one("#schism-graph", SchismGraph)
        graph.update_graph(results)
        
        # Re-enable input
        self.query_one("#target-input", Input).disabled = False
        self.query_one("#target-input", Input).focus()

