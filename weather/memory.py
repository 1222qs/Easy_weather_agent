from collections import defaultdict
from typing import Any

SESSION_MESSAGES: dict[str, list[Any]] = defaultdict(list)

MAX_MESSAGES = 10


# 简单滑动窗口：只保留最近 MAX_MESSAGES 条消息，生产环境可以改成按 token 裁剪。
def trim_messages(messages: list[Any]) -> list[Any]:

    if len(messages) <= MAX_MESSAGES:
        return messages

    return messages[-MAX_MESSAGES:]


def get_messages(session_id: str) -> list[Any]:
    return SESSION_MESSAGES[session_id]


def save_messages(session_id: str, messages: list[Any]) -> None:
    SESSION_MESSAGES[session_id] = trim_messages(messages)