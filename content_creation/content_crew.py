from crewai import Crew, Process

from agents.research_agent import research_agent
from agents.writer_agent import writer_agent
from agents.editor_agent import editor_agent
from agents.seo_agent import seo_agent
from agents.publisher_agent import publisher_agent

from tasks.research_task import research_task
from tasks.writing_task import writing_task
from tasks.editing_task import editing_task
from tasks.seo_task import seo_task
from tasks.publishing_task import publishing_task


content_crew = Crew(

    agents=[
        research_agent,
        writer_agent,
        editor_agent,
        seo_agent,
        publisher_agent
    ],

    tasks=[
        research_task,
        writing_task,
        editing_task,
        seo_task,
        publishing_task
    ],

    process=Process.sequential,

    verbose=True
)