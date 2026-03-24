from __future__ import annotations

import requests
import feedparser
from utils import clean_text, slug_hash
from config import NEWS_API_KEY, RSS_FEEDS, MAX_ARTICLES, TOPIC


class NewsFetcher:
    def fetch_rss_articles(self) -> list[dict]:
        articles: list[dict] = []
        for feed_url in RSS_FEEDS:
            parsed = feedparser.parse(feed_url)
            for entry in parsed.entries[:10]:
                title = clean_text(entry.get("title", ""))
                summary = clean_text(entry.get("summary", ""))
                link = entry.get("link", "")
                if not title or not link:
                    continue
                articles.append(
                    {
                        "id": slug_hash(link),
                        "title": title,
                        "summary": summary,
                        "url": link,
                        "source": parsed.feed.get("title", "RSS Feed"),
                    }
                )
        return articles

    def fetch_newsapi_articles(self) -> list[dict]:
        if not NEWS_API_KEY:
            return []
        response = requests.get(
            "https://newsapi.org/v2/everything",
            params={
                "q": TOPIC,
                "language": "en",
                "sortBy": "publishedAt",
                "pageSize": 20,
                "apiKey": NEWS_API_KEY,
            },
            timeout=20,
        )
        response.raise_for_status()
        payload = response.json()
        articles: list[dict] = []
        for item in payload.get("articles", []):
            title = clean_text(item.get("title", ""))
            summary = clean_text(item.get("description", ""))
            link = item.get("url", "")
            source = item.get("source", {}).get("name", "NewsAPI")
            if not title or not link:
                continue
            articles.append(
                {
                    "id": slug_hash(link),
                    "title": title,
                    "summary": summary,
                    "url": link,
                    "source": source,
                }
            )
        return articles

    def get_ranked_articles(self) -> list[dict]:
        combined = self.fetch_rss_articles() + self.fetch_newsapi_articles()
        unique: dict[str, dict] = {}
        for article in combined:
            unique[article["id"]] = article
        ranked = list(unique.values())
        ranked = sorted(
            ranked,
            key=lambda x: (len(x.get("summary", "")) > 0, len(x.get("title", ""))),
            reverse=True,
        )
        return ranked[:MAX_ARTICLES]
