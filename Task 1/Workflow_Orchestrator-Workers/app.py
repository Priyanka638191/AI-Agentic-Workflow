
from orchestrator import create_task_plan
from workers import execute_worker

print("=" * 60)
print("             AI PROJECT PLANNER")
print("             ORCHESTRATOR-WORKERS")
print("=" * 60)

# Get project idea from user
print("\nEnter your project idea.")
print("Type 'END' on a new line when you finish:\n")

lines = []

while True:
    line = input()

    if line.strip().upper() == "END":
        break

    lines.append(line)

project_idea = "\n".join(lines)


# Validate input
if not project_idea.strip():

    print("\nPlease enter a valid project idea.")

else:

    try:

        # STEP 1: Orchestrator generates tasks
        print("\n" + "=" * 60)
        print("STEP 1: ORCHESTRATOR - GENERATING TASKS")
        print("=" * 60)

        plan = create_task_plan(project_idea)

        print("\nPROJECT NAME:")
        print(plan["project_name"])

        print("\nGENERATED TASKS:")

        for task in plan["tasks"]:
            print("\nTask ID:", task["task_id"])
            print("Title:", task["title"])
            print("Description:", task["description"])


        # STEP 2: Workers execute the tasks
        print("\n" + "=" * 60)
        print("STEP 2: WORKERS - EXECUTING TASKS")
        print("=" * 60)

        worker_results = []

        for task in plan["tasks"]:

            print("\nExecuting Worker for Task:", task["title"])

            result = execute_worker(task, project_idea)

            worker_results.append(result)

            print("\nWORKER RESULT")
            print("-" * 60)
            print("Task ID:", result["task_id"])
            print("Task:", result["title"])
            print("\nCompleted Work:")
            print(result["result"])


        # STEP 3: Completion
        print("\n" + "=" * 60)
        print("AI PROJECT PLANNING COMPLETED!")
        print("Total Tasks:", len(worker_results))
        print("=" * 60)

    except Exception as e:

        print("\nAn error occurred:", e)
