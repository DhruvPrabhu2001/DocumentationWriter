from typing import List
from pydantic import BaseModel, Field


class DocGatheringResult(BaseModel):
    repo: str
    branch: str
    docs: List[str]


class MarkdownOutput(BaseModel):
    markdown: str = Field(..., description="Docusaurus Markdown text")
