import hashlib
import json

from app.services.embedding_input import build_embedding_input


def test_embedding_input_is_normalized_versioned_and_ordered():
    source_values = (
        "  Cafe\u0301\r\nTitle ",
        "  First line\r\nSecond line  ",
        "  Summary  ",
    )
    result = build_embedding_input(*source_values)
    repeated = build_embedding_input(*source_values)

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
    assert repeated == result


def test_empty_title_and_content_remain_explicit_canonical_fields():
    result = build_embedding_input("", "", None)

    assert json.loads(result.canonical_source) == [
        ["format", "memory-v1"],
        ["title", ""],
        ["content", ""],
    ]
    assert result.text == (
        "Aura memory embedding\nFormat: memory-v1\nTitle:\n\nContent:\n"
    )
    assert (
        result.source_fingerprint
        == hashlib.sha256(result.canonical_source.encode("utf-8")).hexdigest()
    )


def test_long_content_is_preserved_without_truncation():
    long_content = ("Long memory text. " * 20_000) + "final marker"

    result = build_embedding_input("Long title", long_content, None)

    assert json.loads(result.canonical_source)[2] == ["content", long_content]
    assert result.text.endswith(f"Content:\n{long_content}")
    assert (
        result.source_fingerprint
        == hashlib.sha256(result.canonical_source.encode("utf-8")).hexdigest()
    )


def test_builder_does_not_modify_original_stored_content():
    stored_content = "  Cafe\u0301\r\nKeep these exact stored bytes.  "
    original_content = stored_content

    result = build_embedding_input("Title", stored_content, "Summary")

    assert "Café\nKeep these exact stored bytes." in result.text
    assert stored_content == original_content


def test_absent_summary_is_omitted_and_does_not_change_with_empty_summary():
    without_summary = build_embedding_input("Title", "Content", None)
    with_empty_summary = build_embedding_input("Title", "Content", " \r\n ")

    assert without_summary == with_empty_summary
    assert "Summary:" not in without_summary.text
