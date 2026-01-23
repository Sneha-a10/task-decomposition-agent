from typing import List

from task_agent.planning.task import Task


def document_templates() -> List[Task]:
    return [
        Task(
            task_id="read_document",
            description="Read the document from disk",
            expected_outputs=["content"],
            allowed_tools=["filesystem"],
        ),
        Task(
            task_id="structure_summary",
            description="Structure the extracted points into a clean outline",
            expected_outputs=["structured_summary"],
            allowed_tools=["llm"],
        ),
    ]


def data_templates() -> List[Task]:
    return [
        Task(
            task_id="inspect_data",
            description="Inspect the dataset and identify relevant fields",
            expected_outputs=["data_overview"],
            allowed_tools=["filesystem"],
        ),
        Task(
            task_id="analyze_data",
            description="Analyze the data to answer the goal",
            expected_outputs=["analysis_result"],
            allowed_tools=["python"],
        ),
    ]


def reasoning_templates() -> List[Task]:
    return [
        Task(
            task_id="decompose_problem",
            description="Break the problem into smaller reasoning steps",
            expected_outputs=["subproblems"],
            allowed_tools=["llm"],
        ),
        Task(
            task_id="solve_subproblems",
            description="Solve each subproblem step by step",
            expected_outputs=["final_answer"],
            allowed_tools=["llm"],
        ),
    ]


def code_readonly_templates() -> List[Task]:
    return [
        Task(
            task_id="read_code",
            description="Read and understand the given code",
            expected_outputs=["code_summary"],
            allowed_tools=["filesystem", "llm"],
        ),
        Task(
            task_id="explain_code",
            description="Explain what the code does and how it works",
            expected_outputs=["code_explanation"],
            allowed_tools=["llm"],
        ),
    ]
