from __future__ import annotations

import hashlib
import re
from datetime import datetime, timezone


def slug_hash(text: str) -> str:
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def clean_text(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text or "")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def utc_now_readable() -> str:
    return datetime.now(timezone.utc).strftime("%B %d, %Y")
