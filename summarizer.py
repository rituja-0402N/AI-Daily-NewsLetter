from __future__ import annotations

from openai import OpenAI
from config import OPENAI_API_KEY, TOPIC

client = OpenAI(api_key=OPENAI_API_KEY)


class Summarizer:
    def summarize_articles(self, articles: list[dict]) -> list[dict]:
        summarized: list[dict] = []
        for article in articles:
            prompt = f"""
You are writing a daily newsletter about {TOPIC}.
Summarize this article in 2 concise bullet-style sentences.
Keep it clear, useful, and non-hype.

Title: {article['title']}
Summary: {article['summary']}
Source: {article['source']}
URL: {article['url']}
""".strip()

            response = client.responses.create(
                model="gpt-4.1-mini",
                input=prompt,
            )
            summary_text = response.output_text.strip()
            summarized.append({**article, "ai_summary": summary_text})
        return summarized
