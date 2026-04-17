## AI Coding Assistant

An AI-powered code generation app built with `LangGraph`, `LangChain`, `OpenAI`, and `Streamlit`.

It takes a plain-English product prompt, turns it into a structured implementation plan, and generates code files into `output-code/`. The app also shows the live workflow state so you can see which stage is currently planning, designing, or writing code.

### What This Project Does

- Accepts a user prompt from a Streamlit interface
- Uses a multi-step LangGraph workflow instead of a single LLM call
- Breaks the request into a project plan and implementation tasks
- Writes generated files into `output-code/`
- Visualizes the active workflow and execution DAG in the UI

### How It Works

The project uses a three-stage agent pipeline:

1. `Planner`
Creates a structured project plan from the user prompt.

2. `Architect`
Converts the project plan into ordered implementation tasks.

3. `Coder`
Processes the tasks one by one and writes files using controlled tools.

### LangGraph Pipeline

```text
+----------------+
|  User Prompt   |
+----------------+
        |
        v
+----------------+
|    Planner     |
| Build app plan |
+----------------+
        |
        v
+----------------------+
|      Architect       |
| Build task sequence  |
+----------------------+
        |
        v
+----------------------+
|        Coder         |
| Execute current step |
+----------------------+
        |
   +----+----+
   | More?   |
   | steps    |
   +----+----+
        | yes
        v
   (loop to Coder)
        |
        no
        v
+----------------+
| Generated Code |
|  in output-code|
+----------------+
```

### Tech Stack

- `Python`
- `LangGraph`
- `LangChain`
- `OpenAI`
- `Streamlit`
- `Pydantic`


### Main App UI

![Main code generation UI](Resources/UI.png)

### Generated Output UI

![Generated code output UI](Resources/Output.png)

## Run Locally

1. Create a `.env` file with:

```env
OPENAI_API_KEY=your_openai_api_key
```

2. Install dependencies:

```bash
uv sync
```

3. Start the Streamlit app:

```bash
uv run streamlit run main.py
```

4. Open the local Streamlit URL shown in the terminal.

### Output

Generated files are written to:

```text
output-code/
```

### Notes

- The app uses a controlled file-writing layer so generated files stay inside `output-code/`.
- The workflow is intentionally split into planning, architecture, and coding stages to make generation more structured and observable.

