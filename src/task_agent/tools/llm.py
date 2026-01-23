from typing import Any, Dict

from transformers import pipeline

from task_agent.tools.base import Tool


class LocalSummarizationLLMTool(Tool):
    name = "llm"

    def __init__(self):
        self.summarizer = pipeline(
            "summarization",
            model="facebook/bart-large-cnn",
        )

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        text = inputs.get("text")
        if not text:
            raise ValueError("LLM tool requires 'text' input")

        MAX_CHARS = 4000
        text = text[:MAX_CHARS]

        summary = self.summarizer(
            text,
            max_length=130,
            min_length=30,
            do_sample=False,
        )[0]["summary_text"]

        return {"document_summary": summary}
