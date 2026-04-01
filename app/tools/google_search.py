from __future__ import annotations


def search_topic(topic: str) -> list[dict]:
    base = topic.strip() or "emerging creator trends"
    return [
        {
            "title": f"{base.title()} market conversations",
            "url": "https://example.com/market-conversations",
            "snippet": "Conversation summaries and recurring pain points from niche communities.",
        },
        {
            "title": f"{base.title()} audience questions",
            "url": "https://example.com/audience-questions",
            "snippet": "High-intent questions that creators and operators keep revisiting.",
        },
        {
            "title": f"{base.title()} content angles",
            "url": "https://example.com/content-angles",
            "snippet": "Formats and hooks that can be repurposed into social or long-form content.",
        },
    ]
