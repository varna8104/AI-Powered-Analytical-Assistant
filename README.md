# AI-Powered Analytical Assistant

A robust, Text-to-SQL analytical tool designed to bridge the gap between natural language input and structured FMCG sales data. This assistant dynamically introspects database schemas to generate accurate SQL queries and provides human-readable business insights.

## Project Structure
- `app.py`: The core agentic logic, handling natural language input and query interpretation.
- `setup_db.py`: Database initialization script to transform raw CSV data into a searchable SQLite database.
- `fmcg_sales_marketing_profitability_2023_2025.csv`: The primary analytical dataset.
- `requirements.txt`: Project dependencies.

## Features
- **Dynamic Schema Discovery**: Automatically detects database structures to ground LLM reasoning.
- **Text-to-SQL Pipeline**: Converts natural language into clean, executable SQLite queries.
- **Analytical Synthesis**: Uses an LLM to interpret raw data results into actionable business summaries.
- **Error-Resilient**: Implemented strict parsing to ensure SQL commands are received by the database in valid formats.

## Quick Start
1.  **Clone the repository.**
2.  **Setup the environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```
3.  **Configure API**: Create a `.env.local` file and add your Groq API key:
    ```text
    GROQ_API_KEY=your_actual_api_key_here
    ```
4.  **Initialize Database**:
    ```bash
    python setup_db.py
    ```
5.  **Run Assistant**:
    ```bash
    python app.py
    ```

## Design Philosophy
This project prioritizes **Accuracy over Latency**. By performing dynamic schema introspection at runtime, the assistant ensures high-fidelity SQL generation, preventing errors caused by stale database metadata.