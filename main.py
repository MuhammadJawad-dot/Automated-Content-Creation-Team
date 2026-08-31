# from content_creation.content_crew import content_crew
# from content_creation.human_review import human_review


# inputs = {
#     "topic": "AI agents in software development",

#     "target_audience": (
#         "beginner and intermediate software developers"
#     ),

#     "content_type": "blog article",

#     "tone": "professional and beginner-friendly",

#     "word_count": 1500,

#     "primary_keyword": "AI agents"
# }


# # ============================================================
# # STEP 1
# # RUN COMPLETE CONTENT CREATION CREW
# # ============================================================

# print("\n")
# print("=" * 80)
# print("STARTING CONTENT CREATION CREW")
# print("=" * 80)

# result = content_crew.kickoff(
#     inputs=inputs
# )


# # ============================================================
# # STEP 2
# # HUMAN REVIEW
# # ============================================================

# review = human_review(result)


# # ============================================================
# # STEP 3
# # HANDLE HUMAN DECISION
# # ============================================================

# if review["status"] == "approved":

#     print("\n")
#     print("=" * 80)
#     print("CONTENT APPROVED")
#     print("=" * 80)

#     print("\nThe content is ready for publishing.")


# elif review["status"] == "rejected":

#     print("\n")
#     print("=" * 80)
#     print("CONTENT REJECTED")
#     print("=" * 80)

#     print("\nFeedback:")
#     print(review["feedback"])


# elif review["status"] == "changes_requested":

#     print("\n")
#     print("=" * 80)
#     print("CHANGES REQUESTED")
#     print("=" * 80)

#     print("\nFeedback:")
#     print(review["feedback"])

#     print(
#         "\nRevision workflow will be added next."
#     )

from content_creation.content_crew import content_crew
from content_creation.human_review import human_review
from content_creation.save_content import save_content
from tasks.revision_task import create_revision_task

from crewai import Crew, Process

from agents.editor_agent import editor_agent


# ============================================================
# USER INPUT
# ============================================================

inputs = {
    "topic": "AI agents in software development",

    "target_audience": (
        "beginner and intermediate software developers"
    ),

    "content_type": "blog article",

    "tone": "professional and beginner-friendly",

    "word_count": 1500,

    "primary_keyword": "AI agents"
}


# ============================================================
# STEP 1
# RUN COMPLETE CONTENT CREATION CREW
# ============================================================

print("\n")
print("=" * 80)
print("STARTING CONTENT CREATION CREW")
print("=" * 80)

result = content_crew.kickoff(
    inputs=inputs
)


# ============================================================
# STEP 2
# HUMAN REVIEW LOOP
# ============================================================

current_result = result

while True:

    review = human_review(
        current_result
    )

    # --------------------------------------------------------
    # APPROVED
    # --------------------------------------------------------

    if review["status"] == "approved":

        print("\n")
        print("=" * 80)
        print("CONTENT APPROVED")
        print("=" * 80)

        file_path = save_content(
            current_result
        )

        print(
            f"\nFinal content saved to: {file_path}"
        )

        break

    # --------------------------------------------------------
    # REJECTED
    # --------------------------------------------------------

    elif review["status"] == "rejected":

        print("\n")
        print("=" * 80)
        print("CONTENT REJECTED")
        print("=" * 80)

        print(
            "\nReason:",
            review["feedback"]
        )

        break

    # --------------------------------------------------------
    # CHANGES REQUESTED
    # --------------------------------------------------------

    elif review["status"] == "changes_requested":

        print("\n")
        print("=" * 80)
        print("REVISION STARTING")
        print("=" * 80)

        revision_task = create_revision_task(
            final_content=current_result,
            human_feedback=review["feedback"]
        )

        revision_crew = Crew(

            agents=[
                editor_agent
            ],

            tasks=[
                revision_task
            ],

            process=Process.sequential,

            verbose=True
        )

        revised_result = revision_crew.kickoff(
            inputs=inputs
        )

        current_result = revised_result

        print("\nRevision complete.")
        print("Sending revised content back for human review...")