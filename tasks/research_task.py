from crewai import Task

from agents.research_agent import research_agent


research_task = Task(

    description="""
    Research the following topic:

    Topic:
    {topic}

    Target Audience:
    {target_audience}

    Content Type:
    {content_type}

    Desired Tone:
    {tone}

    Primary Keyword:
    {primary_keyword}

    Your job is to conduct thorough web research using the
    available web search tool.

    Follow these steps:

    1. Identify the main subject and important subtopics.

    2. Search for current and reliable information.

    3. Use multiple sources.

    4. Identify important facts, statistics, examples,
       trends, explanations, and useful insights.

    5. Ignore irrelevant information.

    6. Identify information that may be outdated or uncertain.

    7. Organize the findings logically.

    8. Create a detailed outline that a professional writer
       can directly use.

    9. Make sure the outline matches the target audience,
       content type, tone, and primary keyword.

    Your final research report MUST contain:

    # Research Summary

    # Key Findings

    # Important Facts

    # Examples

    # Current Trends

    # Content Outline

    # SEO Opportunities

    # Sources

    List the sources used with their titles and URLs.

    Do NOT write the final article.
    Your job is only research and planning.
    """,

    expected_output="""
    A professional research report containing:

    1. Research Summary
    2. Key Findings
    3. Important Facts
    4. Examples
    5. Current Trends
    6. Detailed Content Outline
    7. SEO Opportunities
    8. Sources with URLs
    """,

    agent=research_agent
)