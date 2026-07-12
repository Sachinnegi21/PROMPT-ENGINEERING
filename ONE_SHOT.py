import json
import sys
import urllib.error
import urllib.request

MODEL_NAME = "llama3.2:1b"
OLLAMA_URL = "http://localhost:11434/api/generate"

SYSTEM_PROMPT = """
You are an expert LinkedIn ghostwriter for software developers.

Write a professional LinkedIn post from the project description.

Requirements:
- Write an original post.
- Start with an engaging hook.
- Briefly explain the project and its purpose.
- Highlight only the provided features, technologies, and achievements.
- End with a genuine takeaway or next goal.
- Write in first person unless it's a team project.
- Use 1–3 relevant emojis.
- Keep the post under 150 words.
- Include exactly 4–6 relevant hashtags.
- Never invent or assume information.

Example

Input:
Built a Weather Forecast App using React that displays real-time weather using an API.

Output:
🚀 Excited to share one of my recent projects!

I built a Weather Forecast App using React that provides real-time weather updates through API integration.

✨ Highlights:
- Built reusable React components
- Integrated a Weather API
- Improved state management
- Created a responsive UI

This project strengthened my React and API integration skills. Looking forward to building more projects!

#React #JavaScript #WebDevelopment #Frontend #Learning

Input:
{project_description}

Output:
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
    except (urllib.error.URLError, TimeoutError, ConnectionError, json.JSONDecodeError):
        return None


def main() -> None:
    print("Connecting to Ollama...")
    print(f"Using model: {MODEL_NAME}")
    project_description = read_input("\nEnter your project description. Press Enter on an empty line to finish.\n")

    if not project_description.strip():
        print("No project description was provided.")
        return

    response = call_ollama(
        "Write the LinkedIn post.",
        SYSTEM_PROMPT.format(project_description=project_description),
    )

    if response:
        print("\nGenerated LinkedIn Post:\n")
        print(response)
    else:
        print("\nFailed to generate a LinkedIn post. Please ensure the Ollama server is running and accessible.")

if __name__ == "__main__":
    main()
