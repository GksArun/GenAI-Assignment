# Python, Automation & AI Learning Journey

## Table of Contents

1. RPA & Automation
2. Backend & REST APIs (FastAPI)
3. Frontend Interfaces (Streamlit)
4. Prompt Engineering Frameworks
5. LLM Architectures: Open vs. Closed Models

---

## 1. RPA & Automation

Scripts built to automate repetitive desktop and browser workflows:

- **`PyAutoGUI`** — Desktop GUI automation (mouse movements, clicks, keyboard inputs, and screen-based workflows).
- **`Playwright`** — Headless and headed browser automation, web scraping, and end-to-end web workflow scripting.

---

## 2. Backend & REST APIs (FastAPI)

Lightweight, modern REST endpoints built with **FastAPI**:

- Clean JSON request/response validation
- Interactive Swagger UI documentation at `/docs`
- Fast local server startup via Uvicorn:
    
    ```bash
    uvicorn main:app --reload
    ```
    

---

## 3. Frontend Interfaces (Streamlit)

Interactive web apps and prototype dashboards built directly in Python using **Streamlit** to visualize scripts and interact with backend APIs.

```bash
streamlit run app.py
```

---

## 4. Prompt Engineering Frameworks

Structured approaches practiced for more reliable, repeatable AI outputs:

### Text Prompting

- **RTCFR Framework:** `Role` → `Task` → `Context` → `Few-Shot` → `Response` Helps eliminate vague outputs by clearly defining who the model is, what it should do, relevant background, examples, and output format.
- **Reverse Prompting:** Providing a target output first and asking the LLM to generate the optimal prompt needed to reproduce it.

### Image & Video Prompting (Gemini)

- **JSON Prompting:** Structuring multimodal prompts cleanly for consistent control.
- **SCALE Framework:** `Subject` • `Composition` • `Action` • `Location` • `Aesthetic`

---

## 5. LLM Architectures: Open vs. Closed Models

Hands-on comparison between running models locally and calling hosted APIs:

| Type | Tool / Provider | Model | Notes |
| --- | --- | --- | --- |
| **Open-Source (Local)** | **Ollama** | `qwen2.5:latest` | Private, offline experimentation right on local hardware |
| **Open-Source (IDE)** | **Hugging Face + VS Code** | `qwen2.5:latest` | Integrated directly inside the editor workflow |
| **Closed-Source (Cloud API)** | **OpenAI API** | `gpt-4o-mini` | Fast cloud-hosted inference via API key |

> **Tip:** Store your API keys in a `.env` file and add `.env` to `.gitignore` so you never commit secrets to GitHub.
> 

---
