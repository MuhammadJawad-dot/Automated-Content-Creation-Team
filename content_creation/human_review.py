def human_review(final_result):
    print("\n")
    print("=" * 80)
    print("FINAL CONTENT - HUMAN REVIEW")
    print("=" * 80)
    print("\n")

    print(final_result)

    print("\n")
    print("=" * 80)
    print("HUMAN APPROVAL")
    print("=" * 80)

    while True:

        choice = input(
            "\nChoose an option:\n"
            "1. Approve\n"
            "2. Reject\n"
            "3. Request changes\n\n"
            "Your choice: "
        ).strip()

        if choice == "1":
            return {
                "status": "approved",
                "feedback": None
            }

        elif choice == "2":

            feedback = input(
                "\nWhy are you rejecting the content?\n> "
            ).strip()

            return {
                "status": "rejected",
                "feedback": feedback
            }

        elif choice == "3":

            feedback = input(
                "\nWhat changes would you like?\n> "
            ).strip()

            return {
                "status": "changes_requested",
                "feedback": feedback
            }

        else:

            print(
                "\nInvalid choice. Please select 1, 2, or 3."
            )