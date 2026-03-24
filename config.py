import os


def get_env(name: str, default: str | None = None, required: bool = False) -> str:
    value = os.getenv(name, default)
    if required and not value:
        raise ValueError(f"Missing required environment variable: {name}")
    return value or ""


OPENAI_API_KEY = get_env("OPENAI_API_KEY", required=True)
SES_SENDER_EMAIL = get_env("SES_SENDER_EMAIL", required=True)
SES_RECIPIENT_EMAILS = [e.strip() for e in get_env("SES_RECIPIENT_EMAILS", required=True).split(",") if e.strip()]
NEWS_API_KEY = get_env("NEWS_API_KEY", default="")
DIGEST_TITLE = get_env("DIGEST_TITLE", default="BriefBot Daily Digest")
TOPIC = get_env("TOPIC", default="AI business news")
MAX_ARTICLES = int(get_env("MAX_ARTICLES", default="8"))
RSS_FEEDS = [u.strip() for u in get_env("RSS_FEEDS", default="").split(",") if u.strip()]
