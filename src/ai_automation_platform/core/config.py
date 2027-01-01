from ai_automation_platform.configs import tools

SOURCES = {
    "habr": "https://habr.com/ru/rss/all/",
    "techcrunch": "https://techcrunch.com/feed/",
}

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_news",
            "description": (
                "Получает последние новости "
                "из указанного RSS-источника."
            ),
            "parameters": GetNewsArgs.model_json_schema(),
        },
    }
]

TOOL_REGISTRY = {
    "get_news": get_news,
}