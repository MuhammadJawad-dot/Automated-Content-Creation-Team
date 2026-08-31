from crewai import Task

from agents.seo_agent import seo_agent
from tasks.editing_task import editing_task


seo_task = Task(

    description="""
    Optimize the professionally edited article for search engines.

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

    The professionally edited article is available through
    the task context.

    Your job is to optimize the article for search while
    maintaining high-quality human-readable content.

    Perform the following:

    1. Identify the primary search intent behind the topic.

    2. Optimize the article title for search intent and
       click-through potential.

    3. Make sure the primary keyword appears naturally
       in important locations.

    4. Identify relevant secondary and semantic keywords.

    5. Improve H1, H2, and H3 headings where appropriate.

    6. Improve the introduction so the topic and search intent
       are clear immediately.

    7. Improve content structure and readability.

    8. Add useful related questions where appropriate.

    9. Remove unnecessary repetition.

    10. Avoid keyword stuffing.

    11. Keep the article factually consistent with the
        research and edited version.

    12. Create an SEO-friendly meta description.

    13. Create an SEO-friendly URL slug.

    14. Suggest relevant internal-link opportunities
        using descriptive anchor text.

    15. Suggest a list of primary, secondary, and semantic
        keywords.

    IMPORTANT:

    Do not add unsupported facts.

    Do not make the article sound unnatural.

    Do not sacrifice readability for SEO.

    Return the complete optimized article.

    Also provide the SEO metadata separately before the article.
    """,

    expected_output="""
    Return a complete SEO optimization report containing:

    # SEO Title

    A search-friendly article title.

    # Meta Description

    A concise search-friendly meta description.

    # URL Slug

    A clean URL slug.

    # Primary Keyword

    The primary keyword.

    # Secondary Keywords

    Relevant secondary keywords.

    # Semantic Keywords

    Relevant related terms and concepts.

    # Search Intent

    The primary search intent.

    # Internal Link Opportunities

    Suggested internal-link topics and anchor text.

    # Optimized Article

    The complete SEO-optimized article.

    The article must remain natural, accurate, readable,
    and useful to the target audience.
    """,

    agent=seo_agent,

    context=[
        editing_task
    ]
)