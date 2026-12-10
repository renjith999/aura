from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr, field_validator

from app.schemas.memory_enrichment import (
    MemoryCategory,
    MemoryEnrichmentCorrection,
    MemoryEntity,
)


class SemanticSearchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    query: StrictStr = Field(min_length=1, max_length=2000)
    limit: StrictInt = Field(default=10, ge=1, le=100)
    category: MemoryCategory | None = None
    tags: list[StrictStr] | None = Field(default=None, max_length=10)
    entities: list[StrictStr] | None = Field(default=None, max_length=20)
    min_importance: StrictInt | None = Field(default=None, ge=1, le=5)

    @field_validator("query")
    @classmethod
    def validate_query(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Query must not be blank.")
        return value

    @field_validator("entities")
    @classmethod
    def normalize_entities(cls, values: list[str] | None) -> list[str] | None:
        if values is None:
            return None
        entities = [value.strip() for value in values]
        if any(not value or len(value) > 100 for value in entities):
            raise ValueError(
                "Entity names must be nonblank and at most 100 characters."
            )
        return entities

    @field_validator("tags")
    @classmethod
    def normalize_tags(cls, values: list[str] | None) -> list[str] | None:
        if values is None:
            return None
        return MemoryEnrichmentCorrection(tags=values).tags


class SemanticSearchMetadata(BaseModel):
    memory_category: str | None = None
    category: str | None = None
    memory_type: str | None = None
    tags: list[str] = Field(default_factory=list)
    entities: list[MemoryEntity] = Field(default_factory=list)
    importance: int | None = None
    is_favorite: bool | None = None


class SemanticSearchResult(BaseModel):
    id: str
    title: str
    content: str
    metadata: SemanticSearchMetadata
    similarity: float
