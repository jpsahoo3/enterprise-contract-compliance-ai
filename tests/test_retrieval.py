# tests/test_retrieval.py

from app.evaluation.rag_evaluator import RAGEvaluator


class MockDocument:
    def __init__(self, content):
        self.page_content = content


def test_retrieval_precision():
    """
    Test retrieval precision baseline.
    """

    evaluator = RAGEvaluator()

    docs = [
        MockDocument(
            "This contract includes indemnify and liability clauses"
        ),
        MockDocument(
            "Termination rights and payment obligations are defined"
        )
    ]

    expected_keywords = [
        "indemnify",
        "liability",
        "termination"
    ]

    score = evaluator.calculate_retrieval_precision(
        docs,
        expected_keywords
    )

    assert score > 0.5