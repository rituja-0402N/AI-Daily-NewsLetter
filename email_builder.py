from __future__ import annotations

from utils import utc_now_readable


def build_email_html(title: str, articles: list[dict]) -> str:
    items = []
    for article in articles:
        items.append(
            f"""
            <div style='padding:16px 0;border-bottom:1px solid #e5e7eb;'>
                <div style='font-size:18px;font-weight:700;color:#111827;margin-bottom:8px;'>
                    {article['title']}
                </div>
                <div style='font-size:13px;color:#6b7280;margin-bottom:10px;'>Source: {article['source']}</div>
                <div style='font-size:15px;line-height:1.6;color:#374151;white-space:pre-line;margin-bottom:10px;'>
                    {article['ai_summary']}
                </div>
                <a href='{article['url']}' style='display:inline-block;padding:10px 14px;background:#111827;color:#ffffff;text-decoration:none;border-radius:8px;'>Read article</a>
            </div>
            """.strip()
        )

    return f"""
    <html>
      <body style="margin:0;padding:0;background:#f9fafb;font-family:Arial,sans-serif;">
        <div style="max-width:760px;margin:0 auto;padding:32px 20px;">
          <div style="background:#ffffff;border-radius:18px;padding:28px;box-shadow:0 4px 24px rgba(0,0,0,0.06);">
            <div style="font-size:28px;font-weight:800;color:#111827;margin-bottom:8px;">{title}</div>
            <div style="font-size:14px;color:#6b7280;margin-bottom:24px;">{utc_now_readable()} · Top AI news in one quick read</div>
            {''.join(items)}
            <div style="font-size:12px;color:#9ca3af;padding-top:20px;">Generated automatically with AWS Lambda + SES.</div>
          </div>
        </div>
      </body>
    </html>
    """.strip()
