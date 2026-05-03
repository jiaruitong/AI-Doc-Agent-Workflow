import argparse
import json
from pathlib import Path
from doc_agent_workflow.models import TaskSpec
from doc_agent_workflow.pipeline import run_workflow
from doc_agent_workflow.utils.file_loader import load_text


def main() -> None:
    parser = argparse.ArgumentParser(description="Run AI Doc Agent Workflow")
    parser.add_argument("--input", required=True, help="Input TXT/DOCX/XLSX file")
    parser.add_argument("--task", required=True, help="Task JSON file")
    parser.add_argument("--output", default="outputs/result.md", help="Output markdown file")
    args = parser.parse_args()

    raw_text = load_text(args.input)
    task_data = json.loads(Path(args.task).read_text(encoding="utf-8"))
    task = TaskSpec(**task_data)
    result = run_workflow(raw_text, task)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(result.final_output, encoding="utf-8")
    print(f"Saved result to {output_path}")
    print(f"Estimated tokens: {result.token_estimate}")


if __name__ == "__main__":
    main()
