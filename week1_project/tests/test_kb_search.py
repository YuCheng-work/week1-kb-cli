import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from kb_search import build_answer, load_docs, search, tokenize

DATA_PATH = PROJECT_ROOT / "data" / "faq.json"


class TestKnowledgeBase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.docs = load_docs(DATA_PATH)

    def test_load_docs(self):
        self.assertEqual(len(self.docs), 10)
        self.assertIn("title", self.docs[0])
        self.assertIn("content", self.docs[0])
        self.assertIn("tags", self.docs[0])

    def test_tokenize_chinese(self):
        tokens = tokenize("怎么退货？")
        self.assertIn("退货", tokens)
        self.assertIn("怎么", tokens)

    def test_tokenize_english_and_numbers(self):
        tokens = tokenize("Python 3.12 和 AI")
        self.assertIn("python", tokens)
        self.assertIn("3", tokens)
        self.assertIn("12", tokens)
        self.assertIn("ai", tokens)

    def test_search_return_policy(self):
        results = search(self.docs, "七天无理由退货")
        self.assertGreater(len(results), 0)
        self.assertEqual(results[0][0]["id"], "doc-001")
        self.assertGreaterEqual(results[0][1], 1)

    def test_search_return_process(self):
        results = search(self.docs, "怎么申请退货")
        self.assertGreater(len(results), 0)
        self.assertEqual(results[0][0]["id"], "doc-002")

    def test_search_invoice(self):
        results = search(self.docs, "发票怎么开")
        self.assertGreater(len(results), 0)
        self.assertEqual(results[0][0]["id"], "doc-007")

    def test_search_no_result(self):
        results = search(self.docs, "外星人入侵")
        self.assertEqual(results, [])

    def test_top_k(self):
        results = search(self.docs, "退货", top_k=2)
        self.assertLessEqual(len(results), 2)

    def test_build_answer_no_result(self):
        answer = build_answer([])
        self.assertIn("没有找到", answer)
        self.assertIn("转人工", answer)

    def test_build_answer_with_result(self):
        results = search(self.docs, "发票怎么开")
        answer = build_answer(results)
        self.assertIn("发票申请", answer)


if __name__ == "__main__":
    unittest.main()
