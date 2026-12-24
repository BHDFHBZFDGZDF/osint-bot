"""
Telegram HTML Formatting Helpers
"""

from telegram.constants import ParseMode


def bold(text: str) -> str:
    return f"{text}"


def italic(text: str) -> str:
    return f"{text}"


def code(text: str) -> str:
    return f"{text}"


def pre(text: str) -> str:
    return f"<pre>{text}</pre>"


def link(label: str, url: str) -> str:
    return f'<a href="{url}">{label}</a>'


def escape_html(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
