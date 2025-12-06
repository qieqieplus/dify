from enum import StrEnum, auto
from typing import Any

from pydantic import BaseModel, Field

from .common import I18nObject


class ToolLabelEnum(StrEnum):
    SEARCH = "search"
    IMAGE = "image"
    VIDEOS = "videos"
    WEATHER = "weather"
    FINANCE = "finance"
    DESIGN = "design"
    TRAVEL = "travel"
    SOCIAL = "social"
    NEWS = "news"
    MEDICAL = "medical"
    PRODUCTIVITY = "productivity"
    EDUCATION = "education"
    BUSINESS = "business"
    ENTERTAINMENT = "entertainment"
    UTILITIES = "utilities"
    RAG = "rag"
    OTHER = "other"


class ToolProviderIdentity(BaseModel):
    author: str = Field(..., description="The author of the tool")
    name: str = Field(..., description="The name of the tool")
    description: I18nObject = Field(..., description="The description of the tool")
    icon: str = Field(..., description="The icon of the tool")
    label: I18nObject = Field(..., description="The label of the tool")
    tags: list[ToolLabelEnum] | None = Field(
        default=[],
        description="The tags of the tool",
    )


class ToolIdentity(BaseModel):
    author: str = Field(..., description="The author of the tool")
    name: str = Field(..., description="The name of the tool")
    label: I18nObject = Field(..., description="The label of the tool")
    provider: str = Field(..., description="The provider of the tool")
    icon: str | None = None


class ToolDescription(BaseModel):
    human: I18nObject = Field(..., description="The description presented to the user")
    llm: str = Field(..., description="The description presented to the LLM")


class ToolParameter(BaseModel):
    class ToolParameterType(StrEnum):
        STRING = "string"
        NUMBER = "number"
        BOOLEAN = "boolean"
        SELECT = "select"
        SECRET_INPUT = "secret-input"
        FILE = "file"
        FILES = "files"

    class ToolParameterForm(StrEnum):
        SCHEMA = auto()
        FORM = auto()
        LLM = auto()

    name: str = Field(..., description="The name of the parameter")
    label: I18nObject = Field(..., description="The label of the parameter")
    type: ToolParameterType = Field(..., description="The type of the parameter")
    required: bool = Field(..., description="Whether the parameter is required")
    form: ToolParameterForm = Field(..., description="The form of the parameter")
    llm_description: str | None = None
    options: list[Any] | None = None


class ToolEntity(BaseModel):
    identity: ToolIdentity
    parameters: list[ToolParameter] = Field(default_factory=list[ToolParameter])
    description: ToolDescription | None = None


class ToolProviderEntity(BaseModel):
    identity: ToolProviderIdentity
    tools: list[ToolEntity] = Field(default_factory=list[ToolEntity])


class ToolInvokeMessage(BaseModel):
    class TextMessage(BaseModel):
        text: str

    class JsonMessage(BaseModel):
        json: dict

    class BlobMessage(BaseModel):
        blob: bytes

    class MessageType(StrEnum):
        TEXT = auto()
        JSON = auto()
        BLOB = auto()

    type: MessageType = MessageType.TEXT
    message: JsonMessage | TextMessage | BlobMessage | None
    meta: dict[str, Any] | None = None
