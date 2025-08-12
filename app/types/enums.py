from enum import Enum


class LangfusePromptEnum(str, Enum):
    """
    Enum representing predefined prompt identifiers for langfuse usage context
    """

    # agents
    KNOWLEDGE_AGENT = "knowledge-agent"
    STRUCTURE_AGENT = "structure-agent"
    DRAFTING_AGENT = "drafting-agent"
    SME_AGENT = "sme-agent"
    REVISION_AGENT = "revision-agent"
    STYLING_AGENT = "styling-agent"
    QA_AGENT = "qa-agent"

    # tasks
    DOC_GATHERING_TASK = "doc-gather-task"
    EXTRACT_HTML_TASK = "extract-html-task"
    DRAFTING_TASK = "drafting-task"
    REVIEW_TASK = "review-task"
    REVISION_TASK = "revision-task"
    STYLING_TASK = "styling-task"
    QA_TASK = "qa-task"
