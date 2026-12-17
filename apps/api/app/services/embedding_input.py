"""Versioned, deterministic source construction for memory embeddings."""

import hashlib
import json
import unicodedata
from dataclasses import dataclass

EMBEDDING_INPUT_VERSION = "memory-v1"


def _normalize(value: str | None) -> str:
    if value is None:
        return ""
    value = unicodedata.normalize(
        "NFC", value.replace("\r\n", "\n").replace("\r", "\n")
    )
    return value.strip()


@dataclass(frozen=True)
class CanonicalEmbeddingInput:
    canonical_source: str
    text: str
    source_fingerprint: str


def build_embedding_input(
    title: str,
    content: str,
    effective_summary: str | None,
) -> CanonicalEmbeddingInput:
    """Create canonical ordered JSON and its human-readable embedding rendering."""
    fields = [
        ["format", EMBEDDING_INPUT_VERSION],
        ["title", _normalize(title)],
        ["content", _normalize(content)],
    ]
    summary = _normalize(effective_summary)
    if summary:
        fields.append(["summary", summary])

    canonical_source = json.dumps(
        fields,
        ensure_ascii=False,
        separators=(",", ":"),
    )
    rendered = [
        "Aura memory embedding",
        f"Format: {EMBEDDING_INPUT_VERSION}",
        f"Title:\n{fields[1][1]}",
        f"Content:\n{fields[2][1]}",
    ]
    if summary:
        rendered.append(f"Summary:\n{summary}")
    return CanonicalEmbeddingInput(
        canonical_source=canonical_source,
        text="\n".join(rendered),
        source_fingerprint=hashlib.sha256(canonical_source.encode("utf-8")).hexdigest(),
    )
