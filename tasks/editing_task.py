from crewai import Task

from agents.editor_agent import editor_agent
from tasks.writing_task import writing_task


editing_task = Task(

    description="""
    Review and improve the article produced by the Writer Agent.

    Original requirements:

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

    The Writer's draft is available through the task context.

    Carefully review the draft for:

    1. Factual consistency with the research.

    2. Grammar and spelling.

    3. Sentence structure.

    4. Clarity and readability.

    5. Logical flow.

    6. Organization and heading structure.

    7. Repetition.

    8. Weak or vague explanations.

    9. Unsupported claims.

    10. Unnecessary filler.

    11. Tone consistency.

    12. Audience suitability.

    13. Appropriate use of examples.

    14. Natural use of the primary keyword.

    15. Introduction quality.

    16. Conclusion quality.

    Preserve useful information from the original draft.

    Do not introduce facts that are not supported by the
    research provided earlier in the workflow.

    Improve the article rather than completely rewriting it
    unnecessarily.

    IMPORTANT:

    Return the complete edited article.

    Do not return only a list of corrections.

    Do not discuss the editing process.

    Do not mention that you are an AI or that another agent
    produced the original draft.
    """,

    expected_output="""
    A complete professionally edited article.

    The output must:

    - Preserve the important information from the research.
    - Correct grammar and spelling.
    - Improve clarity and readability.
    - Improve article structure.
    - Remove unnecessary repetition.
    - Improve weak explanations.
    - Maintain the requested tone.
    - Maintain suitability for the target audience.
    - Keep the primary keyword natural.
    - Contain the complete article rather than editing notes.
    """,

    agent=editor_agent,

    context=[
        writing_task
    ]
)