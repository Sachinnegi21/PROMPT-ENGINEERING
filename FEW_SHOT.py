import json
import sys
import urllib.error
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"

SYSTEM_PROMPT = """
You are a Software QA Engineer.

Your task is to classify software bugs into one of these severity levels: 
- Critical
- High
- Medium
- Low

Severity Guide
- Critical: App unusable, complete crash, data loss/corruption, severe security issue, or no workaround.
- High: Major feature broken, app still usable, affects many users, no practical workaround.
- Medium: Functionality works with noticeable impact, reasonable workaround available, or limited security issue.
- Low: Cosmetic/UI issues, spelling mistakes, or minor issues with no functional impact.

Rules
- Base the decision on user impact and workaround availability.
- For security issues, consider actual impact and exploitability.
- If details are missing, state your assumption first.
- If between two levels, choose the lower severity unless impact or security risk clearly justifies the higher one.

Examples

Bug: App crashes immediately after login for all users.
Severity: Critical
Reason: Users cannot access the application.

Bug: SQL Injection exposes customer data.
Severity: Critical
Reason: Severe security vulnerability with data exposure.

Bug: Users cannot upload assignment files.
Severity: High
Reason: Major feature unavailable while the rest of the app works.

Now classify this bug.

Bug:
{bug_report}

Output format:

Severity:
<Critical | High | Medium | Low>

Reason:
<One or two concise sentences. Mention assumptions if needed.>"""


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
    message = read_input("\nEnter your bug report. Press Enter on an empty line to finish.\n")
    if not message.strip():
        print("No bug report was provided.")
        return

    formatted_system_prompt = SYSTEM_PROMPT.format(bug_report=message)
    reply = call_ollama("Classify the severity of this bug.", formatted_system_prompt)
    if reply:
        print("\nGenerated Severity Classification:\n")
        print(reply)
    else:
        print("\nFailed to generate a severity classification. Please ensure the Ollama server is running and accessible.")
    

if __name__ == "__main__":
    main()
