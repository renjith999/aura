import hashlib
import json

from app.services.embedding_input import build_embedding_input


def test_embedding_input_is_normalized_versioned_and_ordered():
    result = build_embedding_input(
        "  Cafe\u0301\r\nTitle ", "  First line\r\nSecond line  ", "  Summary  "
    )

    assert json.loads(result.canonical_source) == [
        ["format", "memory-v1"],
        ["title", "Café\nTitle"],
        ["content", "First line\nSecond line"],
        ["summary", "Summary"],
    ]
    assert result.text == (
        "Aura memory embedding\nFormat: memory-v1\nTitle:\nCafé\nTitle\n"
        "Content:\nFirst line\nSecond line\nSummary:\nSummary"
    )
    assert (
        result.source_fingerprint
        == hashlib.sha256(result.canonical_source.encode("utf-8")).hexdigest()
    )


def test_absent_summary_is_omitted_and_does_not_change_with_empty_summary():
    without_summary = build_embedding_input("Title", "Content", None)
    with_empty_summary = build_embedding_input("Title", "Content", " \r\n ")

    assert without_summary == with_empty_summary
    assert "Summary:" not in without_summary.text
