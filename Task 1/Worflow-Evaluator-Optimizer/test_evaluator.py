
from evaluator import evaluate_answer

question = "Explain the applications of Machine Learning in healthcare."

answer = """
Machine Learning is a branch of Artificial Intelligence.
It is used in healthcare to predict diseases and analyse
medical images. It helps doctors make better decisions.
It is also used in patient monitoring and drug discovery.
"""

result = evaluate_answer(question, answer)

print("\nEVALUATION RESULTS")
print("--------------------------")

print("Relevance:", result["relevance_score"])
print("Accuracy:", result["accuracy_score"])
print("Completeness:", result["completeness_score"])
print("Clarity:", result["clarity_score"])
print("Overall Score:", result["overall_score"])

print("\nApproved:", result["approved"])

print("\nFeedback:")
print(result["feedback"])
