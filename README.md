# AI Agentic Workflows

A hands-on Python project demonstrating five fundamental LLM workflow patterns inspired by Anthropic's **Building Effective Agents** guide. This repository explores how Large Language Models (LLMs) can be organized into structured workflows to solve different real-world problems.

## About the Project

This project focuses on understanding and implementing different agentic workflow patterns using Python and Google's Gemini API.

Rather than using a single LLM call for every task, these workflows demonstrate how multiple LLM calls can be connected, executed, and coordinated to accomplish more complex objectives.

The repository contains five workflow implementations:

1. Prompt Chaining
2. Routing
3. Parallelization
4. Orchestrator-Workers
5. Evaluator-Optimizer

Each workflow demonstrates a different approach to structuring LLM-based applications.

## Tech Stack

- **Programming Language:** Python
- **LLM Provider:** Google Gemini API
- **SDK:** Google GenAI SDK
- **Environment Management:** Python Virtual Environment
- **Configuration Management:** python-dotenv
- **Development Environment:** Visual Studio Code

## Project Structure

```text
AI-Agentic-Workflow/
│
├── Task 1/
│   │
│   ├── Workflow-Prompt-Chaining/
│   │
│   ├── Workflow-Routing/
│   │
│   ├── Workflow-Parallelization/
│   │
│   ├── Workflow-Orchestrator-Workers/
│   │
│   └── Workflow-Evaluator-Optimizer/
│
├── .gitignore
└── README.md
```

## Implemented Workflows

### 1. Prompt Chaining

**Use Case: Marketing Content Generator**

Prompt Chaining breaks a complex task into a sequence of smaller LLM tasks. The output from one step becomes the input for the next step.

**Implementation:**
- Generate marketing content based on product details.
- Review and improve the generated content.
- Translate the reviewed content into the requested language.

**Key Concepts:**
- Sequential LLM calls
- Prompt design
- Output passing between tasks
- Multi-step LLM workflows

### 2. Routing

**Use Case: College Helpdesk Query Router**

Routing classifies an incoming user query and directs it to the appropriate category or specialized handler.

**Implementation:**
- Accept a student's question.
- Use an LLM to identify the query category.
- Classify queries into Admission, Examination, Fees, Placement, or Other.

**Key Concepts:**
- Query classification
- Intent identification
- Conditional execution
- Task delegation

### 3. Parallelization

**Use Case: AI Assignment Evaluator**

Parallelization divides a task into independent subtasks that can be executed simultaneously.

**Implementation:**

The assignment is evaluated through three independent evaluation tasks:

- Grammar and Spelling Evaluation
- Content Relevance Evaluation
- Structure and Presentation Evaluation

Python's `ThreadPoolExecutor` is used to execute these evaluation tasks concurrently and combine their results.

**Key Concepts:**
- Task decomposition
- Concurrent execution
- ThreadPoolExecutor
- Result aggregation

### 4. Orchestrator-Workers

**Use Case: AI Project Planner**

The Orchestrator-Workers pattern uses a central orchestrator to dynamically break down a complex task into smaller tasks and delegate them to specialized workers.

**Implementation:**
- Accept a project idea from the user.
- The orchestrator analyzes the idea and dynamically generates a task plan.
- Individual workers receive their assigned tasks.
- Workers execute the tasks and generate detailed results.
- The results are collected and displayed.

**Key Concepts:**
- Dynamic task decomposition
- Orchestrator and worker architecture
- LLM-based task planning
- Task delegation
- Result collection

### 5. Evaluator-Optimizer

**Use Case: AI Assignment Answer Improver**

Evaluator-Optimizer uses an iterative feedback loop in which one LLM generates or improves an output while another evaluates its quality.

**Implementation:**
- Generate an initial answer for an assignment question.
- Evaluate the answer based on relevance, accuracy, completeness, and clarity.
- Provide feedback for improvement.
- Refine the answer using the evaluator's feedback.
- Repeat until the answer meets the defined quality criteria or reaches the maximum number of iterations.

**Key Concepts:**
- Generator-Evaluator architecture
- Feedback loops
- Iterative refinement
- Quality evaluation
- Output optimization
