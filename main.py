from textual.app import App, ComposeResult
from lorem_text import lorem
from textual import log, events, getters
from textual.screen import Screen
from textual.widgets import Placeholder, Input, Footer, Static, Header, Button, TabbedContent, TabPane
from card import Custom_Card


class Header(Header):
    DEFAULT_CSS = """
    Header {
        height: 3;
        dock: top;
    }
    """

class Body(Static):
    DEFAULT_CSS = """
    Body {
        background: gray;
        height: 100%;
    }
    """

    def compose(self) -> ComposeResult:
        yield Input("Name", id="rss-name-input")
        yield Input("Paste RSS Feed Link", id="rss-input")
        yield Button("Add", id="add-button")
        yield TabbedContent(id="rss-tab")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button click event."""
        if event.button.id == "add-button":
            rss_link_input = self.query_one("#rss-input", Input).value
            rss_name_input = self.query_one("#rss-name-input", Input).value
            tabbed_content = self.query_one("#rss-tab", TabbedContent)

            # Create a new TabPane with content
            new_pane = TabPane(rss_name_input, Custom_Card(rss_url="http://rss.cnn.com/rss/cnn_topstories.rss"))
            tabbed_content.add_pane(new_pane)
            
class Footer(Footer):
    DEFAULT_CSS = """
    Footer {
        height: 3;
        dock: bottom;
    }
    """


class TweetScreen(Screen):
    def compose(self) -> ComposeResult:
        yield Header()
        yield Footer(id="Footer")
        yield Body(id="Body", expand=True)


class RSS_TUI(App):
    def on_ready(self) -> None:
        self.push_screen(TweetScreen())


if __name__ == "__main__":
    app = RSS_TUI()
    app.run()