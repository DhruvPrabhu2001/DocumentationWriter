from langchain_openai import ChatOpenAI

from app.config.langfuse_config import langfuse_client
from app.types.enums import LangfusePromptEnum
from app.config.app_config import settings

from lib_oriv_tools.utils.agent_utils import create_agent_persona
from lib_oriv_tools.types.enums import LLMModelNameEnum


knowledge_agent = create_agent_persona(
    config=langfuse_client.get_prompt(LangfusePromptEnum.KNOWLEDGE_AGENT).config,
    llm=ChatOpenAI(
        api_key=settings.secret.openai_api_key,
        model=LLMModelNameEnum.GPT_4O_MINI,
        temperature=0.1,
    ),
    verbose=True,
    allow_delegation=False,
    cache=False,
)
struct_agent = create_agent_persona(
    config=langfuse_client.get_prompt(LangfusePromptEnum.STRUCTURE_AGENT).config,
    llm=ChatOpenAI(
        api_key=settings.secret.openai_api_key,
        model=LLMModelNameEnum.GPT_4O_MINI,
        temperature=0.1,
    ),
    verbose=True,
    allow_delegation=False,
    cache=False,
)
drafting_agent = create_agent_persona(
    config=langfuse_client.get_prompt(LangfusePromptEnum.DRAFTING_AGENT).config,
    llm=ChatOpenAI(
        api_key=settings.secret.openai_api_key,
        model=LLMModelNameEnum.GPT_4O_MINI,
        temperature=0.1,
    ),
    verbose=True,
    allow_delegation=False,
    cache=False,
)
sme_agent = create_agent_persona(
    config=langfuse_client.get_prompt(LangfusePromptEnum.SME_AGENT).config,
    llm=ChatOpenAI(
        api_key=settings.secret.openai_api_key,
        model=LLMModelNameEnum.GPT_4O_MINI,
        temperature=0.1,
    ),
    verbose=True,
    allow_delegation=False,
    cache=False,
)
revision_agent = create_agent_persona(
    config=langfuse_client.get_prompt(LangfusePromptEnum.REVISION_AGENT).config,
    llm=ChatOpenAI(
        api_key=settings.secret.openai_api_key,
        model=LLMModelNameEnum.GPT_4O_MINI,
        temperature=0.1,
    ),
    verbose=True,
    allow_delegation=False,
    cache=False,
)
style_agent = create_agent_persona(
    config=langfuse_client.get_prompt(LangfusePromptEnum.STYLING_AGENT).config,
    llm=ChatOpenAI(
        api_key=settings.secret.openai_api_key,
        model=LLMModelNameEnum.GPT_4O_MINI,
        temperature=0.1,
    ),
    verbose=True,
    allow_delegation=False,
    cache=False,
)
qa_agent = create_agent_persona(
    config=langfuse_client.get_prompt(LangfusePromptEnum.QA_AGENT).config,
    llm=ChatOpenAI(
        api_key=settings.secret.openai_api_key,
        model=LLMModelNameEnum.GPT_4O_MINI,
        temperature=0.1,
    ),
    verbose=True,
    allow_delegation=False,
    cache=False,
)
