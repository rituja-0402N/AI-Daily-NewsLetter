from __future__ import annotations

import json
import boto3

from config import DIGEST_TITLE, SES_SENDER_EMAIL, SES_RECIPIENT_EMAILS
from news_fetcher import NewsFetcher
from summarizer import Summarizer
from email_builder import build_email_html

ses = boto3.client("ses")


def send_email(subject: str, html_body: str, recipients: list[str]) -> dict:
    return ses.send_email(
        Source=SES_SENDER_EMAIL,
        Destination={"ToAddresses": recipients},
        Message={
            "Subject": {"Data": subject, "Charset": "UTF-8"},
            "Body": {
                "Html": {"Data": html_body, "Charset": "UTF-8"},
                "Text": {"Data": "Your email client does not support HTML.", "Charset": "UTF-8"},
            },
        },
    )


def lambda_handler(event, context):
    fetcher = NewsFetcher()
    articles = fetcher.get_ranked_articles()

    if not articles:
        return {
            "statusCode": 200,
            "body": json.dumps({"message": "No articles found. Skipping digest."}),
        }

    summarized_articles = Summarizer().summarize_articles(articles)
    html_body = build_email_html(DIGEST_TITLE, summarized_articles)
    ses_response = send_email(DIGEST_TITLE, html_body, SES_RECIPIENT_EMAILS)

    return {
        "statusCode": 200,
        "body": json.dumps(
            {
                "message": "Digest sent successfully",
                "article_count": len(summarized_articles),
                "ses_message_id": ses_response.get("MessageId"),
            }
        ),
    }
