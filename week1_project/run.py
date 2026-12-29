"""Week 1 知识库检索 CLI 的交互入口。

实现 kb_search.py 的 4 个函数后，运行：
    cd week1_project
    python run.py
"""

from kb_search import build_answer, load_docs, search
from pathlib import Path


def main() -> None:
    data_path = Path(__file__).parent / "data" / "faq.json"
    docs = load_docs(data_path)
    print(f"知识库检索 CLI 已加载 {len(docs)} 条文档。输入 q 退出。")
    while True:
        query = input("\n你问：").strip()
        if query.lower() in {"q", "quit", "退出"}:
            print("再见。")
            break
        if not query:
            continue
        results = search(docs, query, top_k=3)
        print(build_answer(results))


if __name__ == "__main__":
    main()
