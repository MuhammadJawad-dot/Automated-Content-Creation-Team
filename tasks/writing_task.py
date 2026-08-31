from crewai import Task

from agents.writer_agent import writer_agent
from tasks.research_task import research_task


writing_task = Task(

    description="""
    Write a complete article based on the research produced by
    the Research Agent.

    Topic:
    {topic}

    Target Audience:
    {target_audience}

    Content Type:
    {content_type}

    Tone:
    {tone}

    Word Count:
    {word_count}

    Primary Keyword:
    {primary_keyword}

    Use the research report provided through the task context.

    Writing requirements:

    1. Follow the approved research and outline.

    2. Do not invent statistics, facts, quotes, or claims.

    3. Make the content useful and informative.

    4. Use a clear introduction.

    5. Organize the article using appropriate H1, H2,
       and H3 headings.

    6. Explain technical concepts clearly.

    7. Use examples where they improve understanding.

    8. Maintain the requested tone.

    9. Write for the specified target audience.

    10. Naturally use the primary keyword without keyword stuffing.

    11. Avoid unnecessary repetition.

    12. End with a useful conclusion.

    IMPORTANT:

    Do not discuss the research process.
    Do not mention that you are an AI.
    Do not mention the agents.
    Output only the article draft.
    """,

    expected_output="""
    A complete, polished first draft of the requested article.

    The draft must include:

    - A strong title
    - Introduction
    - Proper H1/H2/H3 structure
    - Main article content
    - Relevant examples where appropriate
    - Conclusion

    The content must follow the research and outline provided
    by the Research Agent.
    """,

    agent=writer_agent,

    context=[
        research_task
    ]
)