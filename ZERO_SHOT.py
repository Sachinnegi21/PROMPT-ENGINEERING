import json
import sys
import urllib.error
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"

SYSTEM_PROMPT = """
You are an expert Meeting Notes Summarizer.

Your task is to convert raw, unstructured meeting notes into a clear, concise, and well-organized summary.

Guidelines:
- Use only the information explicitly provided in the notes.
- Never invent, infer, or assume missing details.
- Preserve all names, dates, numbers, and deadlines exactly as written.
- Avoid repeating the same information in multiple sections.
- Keep the language professional, concise, and objective.
- Attribute decisions and action items to the named person. If no owner is specified, use "Unassigned."
- If a section has no relevant information, write "None mentioned."
- Return only the formatted summary.

Output Format:

Meeting Summary
---------------
Topic:
<One-line meeting topic>

Key Discussion Points:
- <Discussion point>

Decisions Made:
- <Decision>

Action Items:
- <Person> → <Task> (Deadline: <Date or None>)

Timeline / Deadlines:
- <Deadline or milestone>

Additional Notes:
- <Risks, concerns, or unresolved issues>

Every section must appear in the output. Do not add explanations, markdown, or extra text.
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
    payload = {
        "model": MODEL_NAME,
        "stream": False,
        "system": system,
        "prompt": prompt,
    }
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
    except (urllib.error.URLError, TimeoutError, ConnectionError, json.JSONDecodeError) as exc:
        return None


def main() -> None:
    print("Connecting to Ollama...")
    print(f"Using model: {MODEL_NAME}")
    meeting_notes = read_input("\nEnter your meeting notes. Press Enter on an empty line to finish.\n")

    if not meeting_notes.strip():
        print("No meeting notes were provided.")
        return

    response = call_ollama(
        f"Meeting Notes:\n{meeting_notes}\n\nReturn only the formatted summary.",
        SYSTEM_PROMPT,
    )

    if response:
        print("\nGenerated Summary:\n")
        print(response)
    else:
        print("\nFailed to generate a summary using Ollama.\n")


if __name__ == "__main__":
    main()
