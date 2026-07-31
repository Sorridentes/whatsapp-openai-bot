class ContentItem:
    def __init__(self, text: str, url: str, **kwargs):
        self.text = text
        self.url = url
        self.media_key = kwargs.get("media_key")
        self.mimetype = kwargs.get("mimetype")
        self.caption = kwargs.get("caption")
