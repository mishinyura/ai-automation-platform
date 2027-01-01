import re
from html import unescape
from urllib.request import Request, urlopen

import feedparser

from .schemas import Article, GetNewsArgs


SOURCES = {
    "habr": "https://habr.com/ru/rss/all/",
    "techcrunch": "https://techcrunch.com/feed/",
}

from langchain_core.tools import StructuredTool


def get_news(source: str, limit: int) -> list[dict]:
    args = GetNewsArgs(
        source=source,
        limit=limit,
    )

    request = Request(
        SOURCES[args.source],
        headers={"User-Agent": "AI-Automation/1.0"},
    )

    with urlopen(request, timeout=15) as response:
        feed = feedparser.parse(response.read())

    if feed.bozo and not feed.entries:
        raise RuntimeError("Failed to parse RSS")

    articles = []

    for entry in feed.entries[:args.limit]:
        summary = entry.get("summary", "")
        summary = unescape(re.sub(r"<[^>]+>", "", summary))

        article = Article(
            title=entry.get("title", ""),
            url=entry.get("link", ""),
            summary=summary[:1000],
            published=entry.get("published", ""),
        )

        articles.append(article.model_dump())

    return articles


from langchain_core.tools import StructuredTool


TOOLS = [
    StructuredTool.from_function(
        func=get_news,
        name="get_news",
        description="Получает новости из RSS-источника.",
        args_schema=GetNewsArgs,
    ),
]