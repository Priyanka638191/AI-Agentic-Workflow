
from router import classify_query

print("=" * 50)
print("       COLLEGE HELPDESK QUERY ROUTER")
print("=" * 50)

while True:

    question = input("\nEnter your question (or type 'exit' to quit): ")

    # Exit condition
    if question.lower() == "exit":
        print("\nThank you for using College Helpdesk!")
        break

    if not question.strip():
        print("Please enter a valid question.")
        continue

    try:
        # Classify the question
        category = classify_query(question)

        print("\n" + "-" * 50)
        print("Student Question:", question)
        print("Identified Category:", category)
        print("-" * 50)

    except Exception as e:
        print("\nSomething went wrong:", e)
