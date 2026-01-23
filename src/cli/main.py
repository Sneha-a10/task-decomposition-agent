import argparse
from pathlib import Path

from task_agent.agent import TaskAgent
from task_agent.core.goal import Goal


def parse_inputs(input_args):
    inputs = {}
    for item in input_args or []:
        if "=" not in item:
            raise ValueError(
                f"Invalid --input format: {item}. Use key=value."
            )
        key, value = item.split("=", 1)
        inputs[key] = value
    return inputs


def main():
    parser = argparse.ArgumentParser(description="Task Agent CLI")
    parser.add_argument("goal", type=str, help="High-level goal text")
    parser.add_argument(
        "--domain",
        type=str,
        required=True,
        help="Goal domain (document, data, reasoning, code_readonly)",
    )
    parser.add_argument(
        "--input",
        action="append",
        help="Task input in key=value format (can be repeated)",
    )
    parser.add_argument(
        "--state-dir",
        type=Path,
        default=Path(".task_agent_state"),
        help="Directory to store execution state",
    )

    args = parser.parse_args()
    user_inputs = parse_inputs(args.input)

    agent = TaskAgent(state_dir=args.state_dir)
    goal = Goal(raw_text=args.goal, domain=args.domain)

    run_id = agent.run(goal, user_inputs=user_inputs)
    print(f"Run completed. Run ID: {run_id}")
