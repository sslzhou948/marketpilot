import httpx
from app.services.notifier.base import BaseNotifier, NotificationMessage

class WebhookNotifier(BaseNotifier):
    def __init__(self, url: str):
        self.url = url

    async def send(self, message: NotificationMessage):
        payload = {
            "msgtype": "markdown",
            "markdown": {
                "title": message.title,
                "text": f"## {message.title}\n\n{message.summary}\n\n[查看详情]({message.link})" if message.link else f"## {message.title}\n\n{message.summary}"
            }
        }
        # Note: Different platforms (DingTalk, Feishu, Bark) have different payload formats.
        # This is a generic/DingTalk-like example. We might need specific adapters.
        
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.post(self.url, json=payload)
                resp.raise_for_status()
            except Exception as e:
                print(f"Failed to send webhook: {e}")

class BarkNotifier(BaseNotifier):
    def __init__(self, url: str):
        self.url = url

    async def send(self, message: NotificationMessage):
        # Bark URL format: https://api.day.app/KEY/Title/Body
        # We need to append title and body to the URL
        
        base_url = self.url.rstrip("/")
        # Encode title and body
        import urllib.parse
        title_enc = urllib.parse.quote(message.title)
        body_enc = urllib.parse.quote(message.summary)
        
        full_url = f"{base_url}/{title_enc}/{body_enc}"
        if message.link:
             full_url += f"?url={message.link}"

        async with httpx.AsyncClient() as client:
            try:
                await client.get(full_url)
            except Exception as e:
                print(f"Failed to send Bark notification: {e}")
