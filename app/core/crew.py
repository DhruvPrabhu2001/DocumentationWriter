from typing import List
from crewai import Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import agent, task, CrewBase, crew

from app.core.agents.agents import (
    knowledge_agent,
    struct_agent,
    drafting_agent,
    sme_agent,
    revision_agent,
    style_agent,
    qa_agent,
)


from app.schemas.response_schemas import DocGatheringResult, MarkdownOutput
from app.tools.github_readme_tool import (
    GitHubDocContentFetcherTool,
    GitHubDocsListerTool,
)

from app.config.langfuse_config import langfuse_client
from app.types.enums import LangfusePromptEnum


@CrewBase
class DocumentationCrew:
    agents: List[BaseAgent]
    tasks: List[Task]

    @task
    def doc_gather(self):
        """Return the ordered list of tasks for this crew."""
        return Task(
            config=langfuse_client.get_prompt(LangfusePromptEnum.DOC_GATHERING_TASK).config,  # type: ignore
            agent=self.knowledge_agent(),
            tools=[
                GitHubDocsListerTool(
                    name="GitHub Docs Lister",
                    description="Lists documentation files in the specified GitHub repository.",
                ),
                GitHubDocContentFetcherTool(
                    name="GitHub Doc Content Fetcher",
                    description="Fetches the content of documentation files from the specified GitHub repository.",
                ),
            ],
            output_pydantic=DocGatheringResult,
        )

    @task
    def extract_html(self):
        """Return the ordered list of tasks for this crew."""
        return Task(
            config=langfuse_client.get_prompt(
                LangfusePromptEnum.EXTRACT_HTML_TASK
            ).config,
            agent=self.struct_agent(),  # Attach the agent instance itself
            context=[self.doc_gather()],
        )  # type: ignore

    @task
    def drafting_task(self):
        return Task(
            config=langfuse_client.get_prompt(LangfusePromptEnum.DRAFTING_TASK).config,
            agent=self.drafting_agent(),
            context=[self.extract_html()],
        )  # type: ignore

    @task
    def review_task(self):
        return Task(
            config=langfuse_client.get_prompt(LangfusePromptEnum.REVIEW_TASK).config,
            agent=self.sme_agent(),
            context=[self.drafting_task()],
        )  # type: ignore

    @task
    def revision_task(self):
        return Task(
            config=langfuse_client.get_prompt(LangfusePromptEnum.REVISION_TASK).config,
            agent=self.revision_agent(),
            context=[self.review_task(), self.drafting_task()],
        )  # type: ignore

    @task
    def styling_task(self):
        return Task(
            config=langfuse_client.get_prompt(LangfusePromptEnum.STYLING_TASK).config,
            agent=self.styling_agent(),
            output_pydantic=MarkdownOutput,
            context=[self.revision_task()],
        )  # type: ignore

    @task
    def qa_task(self):
        return Task(
            config=langfuse_client.get_prompt(LangfusePromptEnum.QA_TASK).config,
            agent=self.qa_agent(),
            output_pydantic=MarkdownOutput,
            context=[
                self.doc_gather(),
                self.extract_html(),
                self.drafting_task(),
                self.styling_task(),
            ],
        )  # type: ignore

    @agent
    def struct_agent(self):
        return struct_agent()

    @agent
    def knowledge_agent(self):
        return knowledge_agent()

    @agent
    def drafting_agent(self):
        return drafting_agent()

    @agent
    def sme_agent(self):
        return sme_agent()

    @agent
    def revision_agent(self):
        return revision_agent()

    @agent
    def styling_agent(self):
        return style_agent()

    @agent
    def qa_agent(self):
        return qa_agent()

    @crew
    def crew(self):
        return Crew(
            agents=self.agents,  # Automatically collected by the @agent decorator
            tasks=self.tasks,  # Automatically collected by the @task decorator.
            process=Process.sequential,
            verbose=True,
        )


if __name__ == "__main__":
    inputs = {
        "owner": "VO-Rocket-Unicorn",
        "repo": "us-oriv-components-creation",
        "branch": "main",
    }
    result = DocumentationCrew().crew().kickoff(inputs=inputs)

    print(result)
