from research_crew import research_crew
from approval import approve_research


inputs = {
    "topic": "AI agents in software development",

    "target_audience": (
        "beginner and intermediate software developers"
    ),

    "content_type": "blog article",

    "tone": "professional and beginner-friendly",

    "primary_keyword": "AI agents"
}


# ============================================================
# STEP 1: RESEARCH
# ============================================================

print("\nStarting Research Agent...\n")

research_result = research_crew.kickoff(
    inputs=inputs
)


# ============================================================
# STEP 2: HUMAN APPROVAL
# ============================================================

approval = approve_research(
    research_result
)


# ============================================================
# STEP 3: HANDLE DECISION
# ============================================================

if approval is True:

    print("\n")
    print("=" * 80)
    print("RESEARCH APPROVED")
    print("=" * 80)

    print(
        "\nReady to send research to the Writer Agent."
    )

else:

    print("\n")
    print("=" * 80)
    print("RESEARCH NEEDS IMPROVEMENT")
    print("=" * 80)

    print("\nHuman feedback:")
    print(approval)