from textual.app import App, ComposeResult
from textual import log, events, getters
from textual.screen import Screen
from textual.widgets import Placeholder, Input, Footer, Static, Header, Button
import requests

class Custom_Card(Static):

    def __init__(self, *args, rss_url, **kwargs):
        super().__init__(*args, **kwargs)
        self.rss_url = rss_url

    def update_rss_url(self, new_rss_url):
        self.rss_url = new_rss_url

    async def fetch_rss_info(self):
        response = requests.get(self.rss_url)
        if (response.ok != True):
            log(f"Unable to Fetch RSS URL HTTP Code: {response.status_code}")
        return response.content
    
    async def on_mount(self):
        rss_feed_data = await self.fetch_rss_info()
        self.update(rss_feed_data.decode("utf-8"))

