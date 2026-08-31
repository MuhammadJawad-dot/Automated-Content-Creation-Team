# from crewai import Task

# from agents.editor_agent import editor_agent


# def create_revision_task():

#     return Task(

#         description="""
#         Revise the final content based on human feedback.

#         Original Topic:
#         {topic}

#         Target Audience:
#         {target_audience}

#         Content Type:
#         {content_type}

#         Tone:
#         {tone}

#         Primary Keyword:
#         {primary_keyword}

#         Human feedback:
#         {human_feedback}

#         The final publishing package is available through the
#         task context.

#         Carefully apply the human's requested changes.

#         Requirements:

#         1. Follow the human feedback precisely.

#         2. Preserve accurate and useful information.

#         3. Do not introduce unsupported facts.

#         4. Preserve the SEO requirements where possible.

#         5. Maintain the requested tone.

#         6. Maintain readability.

#         7. Do not unnecessarily rewrite sections that do not
#            need changes.

#         8. Return the complete revised publishing package.

#         Do not discuss the revision process.
#         """,

#         expected_output="""
#         A complete revised publishing package containing:

#         - SEO title
#         - Meta description
#         - URL slug
#         - Primary keyword
#         - Secondary keywords
#         - Semantic keywords
#         - Internal link opportunities
#         - Complete final article
#         - Publishing checklist

#         All requested human changes must be incorporated.
#         """,

#         agent=editor_agent
#     )

from crewai import Task

from agents.editor_agent import editor_agent


def create_revision_task(
    final_content,
    human_feedback
):

    return Task(

        description=f"""
        Revise the final content based on human feedback.

        ORIGINAL TOPIC:
        {{topic}}

        TARGET AUDIENCE:
        {{target_audience}}

        CONTENT TYPE:
        {{content_type}}

        TONE:
        {{tone}}

        PRIMARY KEYWORD:
        {{primary_keyword}}

        HUMAN FEEDBACK:
        {human_feedback}

        CURRENT FINAL CONTENT:
        {final_content}

        Your job is to revise the content according to the
        human's feedback.

        Requirements:

        1. Carefully understand the human's requested changes.

        2. Apply the requested changes.

        3. Preserve accurate information.

        4. Do not introduce unsupported facts.

        5. Preserve SEO elements unless the human asks
           for changes to them.

        6. Maintain the requested tone.

        7. Maintain readability.

        8. Do not unnecessarily rewrite sections that
           do not need changes.

        9. Return the COMPLETE revised publishing package.

        10. Do not explain what you changed.

        11. Do not mention the AI agents.

        12. Do not mention this revision process.
        """,

        expected_output="""
        A complete revised publishing package containing:

        # SEO Title

        # Meta Description

        # URL Slug

        # Primary Keyword

        # Secondary Keywords

        # Semantic Keywords

        # Internal Link Opportunities

        # Final Article

        # Publishing Checklist

        The requested human changes must be incorporated.
        """,

        agent=editor_agent
    )