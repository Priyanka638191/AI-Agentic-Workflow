
from evaluator import evaluate_assignment

print("=" * 60)
print("              AI ASSIGNMENT EVALUATOR")
print("=" * 60)

# Get assignment question
question = input("\nEnter Assignment Question / Topic: ")

# Get assignment content
print("\nEnter Your Assignment Content.")
print("Type 'END' on a new line when you finish:\n")

lines = []

while True:
    line = input()

    if line.strip().upper() == "END":
        break

    lines.append(line)

assignment = "\n".join(lines)


# Validate inputs
if not question.strip() or not assignment.strip():

    print("\nPlease enter both the assignment question and content.")

else:

    try:

        print("\n" + "=" * 60)
        print("THREE AI EVALUATORS ARE ANALYSING YOUR ASSIGNMENT...")
        print("=" * 60)

        # Evaluate assignment using parallel execution
        results = evaluate_assignment(
            question,
            assignment
        )

        # Display grammar result
        print("\n1. GRAMMAR AND SPELLING EVALUATION")
        print("-" * 60)
        print(results["grammar"])

        # Display relevance result
        print("\n2. CONTENT RELEVANCE EVALUATION")
        print("-" * 60)
        print(results["relevance"])

        # Display structure result
        print("\n3. STRUCTURE AND PRESENTATION EVALUATION")
        print("-" * 60)
        print(results["structure"])

        # Final summary
        print("\n" + "=" * 60)
        print("ASSIGNMENT EVALUATION COMPLETED!")
        print("=" * 60)

    except Exception as e:

        print("\nAn error occurred during evaluation:", e)
