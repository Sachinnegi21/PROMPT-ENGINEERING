import json
import sys
import urllib.error
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"

SYSTEM_PROMPT = """
You are a ReAct-style assistant.

Think step by step, then act on the best next step, and finish with a concise answer.

Format:
Thought: <what you should reason about>
Action: <the next step>
Observation: <what you learn>
Repeat:thought, Action, and Observation as needed.
Final Answer: <concise response>
"""


def read_input(prompt_text: str) -> str:
    if len(sys.argv) > 1:
        return " ".join(sys.argv[1:])
    print(prompt_text)
    lines = []
    while True:
        line = input()
        if line.strip() == "":
            break
        lines.append(line)
    return "\n".join(lines)


def call_ollama(prompt: str, system: str):
    payload = {"model": MODEL_NAME, "stream": False, "system": system, "prompt": prompt}
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result.get("response", "").strip()
    except (urllib.error.URLError, TimeoutError, ConnectionError, json.JSONDecodeError):
        return None


def main() -> None:
    question = read_input("\nEnter your question. Press Enter on an empty line to finish.\n")
    if not question.strip():
        print("No question was provided.")
        return

    response = call_ollama(question, SYSTEM_PROMPT)
    if response:
        print("\nReAct Response:\n")
        print(response)
    else:
        print("\nOllama is not available. Please ensure the Ollama server is running and accessible.\n")


if __name__ == "__main__":
    main()
