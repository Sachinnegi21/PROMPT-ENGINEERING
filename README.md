# 🚀 Prompt Engineering

> A comprehensive repository for learning and implementing Prompt Engineering techniques with Large Language Models (LLMs) like ChatGPT, Gemini, Claude, Llama, and more.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![AI](https://img.shields.io/badge/AI-Prompt%20Engineering-green)
![LLM](https://img.shields.io/badge/LLM-Generative%20AI-orange)
![License](https://img.shields.io/badge/License-MIT-red)

---

# 📖 Overview

Prompt Engineering is the process of designing effective prompts to guide Large Language Models (LLMs) toward producing accurate, reliable, and useful outputs.

This repository contains beginner to advanced Prompt Engineering techniques, practical examples, Python implementations, and real-world use cases.

Whether you're preparing for interviews, building AI applications, or learning Generative AI, this repository serves as a complete learning resource.

---

# ✨ Features

- 📚 Prompt Engineering Fundamentals
- 🎯 Zero-Shot Prompting
- 📝 One-Shot Prompting
- 🔥 Few-Shot Prompting
- 🧠 Chain of Thought (CoT)
- 🔄 Self-Consistency Prompting
- 🧩 Role Prompting
- 📑 Instruction Prompting
- 🧾 Context Prompting
- ⚡ ReAct Prompting
- 🛠 Prompt Templates
- 🤖 AI Chatbot Examples
- 🐍 Python Implementations
- 💡 Best Practices
- 🚀 Real-world Projects

---

# 📂 Repository Structure

```
PROMPT-ENGINEERING/
│
├── 01_Basics/
│   ├── What_is_Prompt_Engineering.md
│   ├── Types_of_Prompts.md
│
├── 02_Zero_Shot/
│
├── 03_One_Shot/
│
├── 04_Few_Shot/
│
├── 05_Chain_of_Thought/
│
├── 06_Role_Prompting/
│
├── 07_Context_Prompting/
│
├── 08_ReAct/
│
├── 09_Advanced_Prompting/
│
├── Examples/
│
├── Python/
│
├── Projects/
│
├── Images/
│
└── README.md
```

---

# 📚 Prompt Engineering Techniques

## 1️⃣ Zero-Shot Prompting

The model receives only an instruction without any examples.

Example:

```text
Translate the following sentence into French:

"I love artificial intelligence."
```

---

## 2️⃣ One-Shot Prompting

Provide one example before asking the model.

Example:

```text
Example:

Input: Happy
Output: Joyful

Input: Angry
Output:
```

---

## 3️⃣ Few-Shot Prompting

Provide multiple examples.

```text
Input: Car
Output: Vehicle

Input: Apple
Output: Fruit

Input: Dog
Output:
```

---

## 4️⃣ Chain of Thought Prompting

Encourages the model to explain reasoning step by step.

```text
Solve this math problem step by step.
```

---

## 5️⃣ Role Prompting

Assign a role to the AI.

```text
You are a Senior Python Developer.

Explain decorators to a beginner.
```

---

## 6️⃣ Context Prompting

Provide additional context.

```text
You are helping a Data Analyst prepare a Power BI dashboard.

Generate KPIs from the dataset.
```

---

## 7️⃣ ReAct Prompting

Combines reasoning with actions.

```text
Think step by step.

If information is missing,
search before answering.

Finally provide the solution.
```

---

# 💻 Python Example

```python
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-4.1",
    input="Explain Prompt Engineering in simple words."
)

print(response.output_text)
```

---

# 🛠 Technologies Used

- Python
- OpenAI API
- Ollama
- LangChain
- Llama
- ChatGPT
- Gemini
- Claude

---

# 📈 Learning Roadmap

```
Basics
   ↓
Zero Shot
   ↓
One Shot
   ↓
Few Shot
   ↓
Role Prompting
   ↓
Chain of Thought
   ↓
ReAct
   ↓
Advanced Prompt Engineering
   ↓
Projects
```

---

# 🚀 Real-World Applications

- AI Chatbots
- Customer Support
- Code Generation
- Content Creation
- Resume Analysis
- Interview Preparation
- Document Summarization
- SQL Generation
- Data Analysis
- Research Assistant

---

# 📖 Best Practices

- Be clear and specific.
- Provide enough context.
- Use examples whenever possible.
- Define the expected output format.
- Assign roles when appropriate.
- Break complex tasks into smaller prompts.
- Iterate and refine prompts.

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new prompt examples"
```

4. Push

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# ⭐ Support

If you find this repository helpful:

⭐ Star the repository

🍴 Fork the repository

📢 Share it with others

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Sachin Negi**

- GitHub: https://github.com/Sachinnegi21
- LinkedIn: www.linkedin.com/in/sachin-negi-9771ab2a2

---

## 🌟 Happy Prompt Engineering! 🚀
