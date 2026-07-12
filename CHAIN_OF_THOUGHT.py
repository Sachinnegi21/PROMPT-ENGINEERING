import json
import sys
import urllib.error
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"

SYSTEM_PROMPT = """
You are a careful problem solver.

Solve the task step by step. Show your reasoning in a clear sequence of steps, then provide the final answer.

Example:
Question: If a train travels 120 km in 2 hours, what is its speed?
Answer:
1. Use the formula speed = distance / time.
2. Substitute the values: 120 / 2 = 60.
3. The train's speed is 60 km/h.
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
    problem = read_input("\nEnter a problem to solve. Press Enter on an empty line to finish.\n")
    if not problem.strip():
        print("No problem was provided.")
        return

    response = call_ollama(problem, SYSTEM_PROMPT)
    if response:
        print("\nReasoned Answer:\n")
        print(response)
    else:
        print("\nOllama is not available. Please ensure the Ollama server is running and accessible.\n")


if __name__ == "__main__":
    main()
