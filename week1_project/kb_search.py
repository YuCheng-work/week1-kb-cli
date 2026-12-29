"""Week 1 project: keyword-based knowledge base search.

实现下面 4 个函数后，运行：
    python -m unittest discover -s week1_project/tests -v
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


def load_docs(path: str | Path) -> list[dict[str, Any]]:
    """读取 JSON 文件，返回文档列表。

    要求：
    - 用 UTF-8 编码打开文件；
    - 用 json.load 读取；
    - 如果读到的不是列表，抛出 ValueError。
    """
    raise NotImplementedError("请实现 load_docs")


def tokenize(text: str) -> list[str]:
    """把文本切成 token 列表。

    要求：
    - 全部转小写；
    - 英文和数字连续串作为一个 token，例如 "Python 3.12" -> ["python", "3", "12"]；
    - 中文连续串按相邻两个字切分，例如 "怎么退货" -> ["怎么", "么退", "退货"]；
    - 只有一个汉字时保留这个单字；
    - 标点和空白丢弃。
    """
    raise NotImplementedError("请实现 tokenize")


def search(
    docs: list[dict[str, Any]], query: str, top_k: int = 3
) -> list[tuple[dict[str, Any], int]]:
    """按关键词重合数量检索。

    要求：
    - 查询和文档都先 tokenize；
    - 用集合求交集，交集大小就是分数；
    - 只返回分数大于 0 的文档；
    - 按分数从高到低排序，分数相同按文档 id 升序；
    - 最多返回 top_k 条；
    - 返回 (文档, 分数) 的列表。
    """
    raise NotImplementedError("请实现 search")


def build_answer(results: list[tuple[dict[str, Any], int]]) -> str:
    """把检索结果拼成给用户看的文本。

    要求：
    - 没有结果时，返回包含“没有找到”和“转人工”的提示；
    - 有结果时，列出每条结果的标题、相关度和内容摘要（例如前 60 个字）。
    """
    raise NotImplementedError("请实现 build_answer")
