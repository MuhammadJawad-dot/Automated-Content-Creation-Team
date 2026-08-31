from crewai import Task

from agents.publisher_agent import publisher_agent
from tasks.seo_task import seo_task


publishing_task = Task(

    description="""
    Prepare the SEO-optimized article for final publication.

    The SEO Agent's complete output is available through the
    task context.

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

    Your responsibilities:

    1. Extract the final SEO title.

    2. Extract the meta description.

    3. Extract the URL slug.

    4. Preserve the primary keyword.

    5. Preserve the secondary and semantic keywords.

    6. Preserve useful internal-link opportunities.

    7. Format the article using clean Markdown.

    8. Make sure headings are properly structured.

    9. Make sure paragraphs are readable.

    10. Make lists readable where appropriate.

    11. Remove unnecessary formatting artifacts.

    12. Ensure the final article has a professional structure.

    13. Do NOT introduce new facts.

    14. Do NOT change the meaning of the article.

    15. Do NOT perform major rewriting.

    16. Do NOT mention the agents or the content-generation process.

    The final output must be ready for a human to review and
    publish.
    """,

    expected_output="""
    A complete publishing package containing:

    # Publishing Package

    ## SEO Title

    The final SEO title.

    ## Meta Description

    The final meta description.

    ## URL Slug

    The final URL slug.

    ## Primary Keyword

    The primary keyword.

    ## Secondary Keywords

    A list of secondary keywords.

    ## Semantic Keywords

    A list of semantic keywords.

    ## Internal Link Opportunities

    Suggested internal links and anchor text.

    ## Final Article

    The complete publication-ready article in clean Markdown.

    ## Publishing Checklist

    A short checklist confirming:

    - Title present
    - Meta description present
    - URL slug present
    - Proper heading structure
    - Article formatted
    - Primary keyword included naturally
    - Article ready for human review
    """,

    agent=publisher_agent,

    context=[
        seo_task
    ]
)