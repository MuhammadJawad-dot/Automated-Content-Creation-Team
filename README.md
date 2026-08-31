# CrewAI Content Generator

An automated AI-powered content generation pipeline built with **CrewAI** and **Streamlit**.

This project uses multiple specialized AI agents working together to research, write, edit, and optimize high-quality blog articles and content based on user inputs.

## AI Agents Included:
- **Research Agent**: Scours the web using Tavily for up-to-date facts, trends, and examples.
- **Writer Agent**: Transforms research and outlines into an engaging first draft.
- **Editor Agent**: Reviews and revises content for grammar, flow, and readability.
- **SEO Agent**: Optimizes the article for search engines without sacrificing natural tone.
- **Publisher Agent**: Formats the final output into a clean, ready-to-publish Markdown file.

## Features
- Interactive **Streamlit Web UI** (`app.py`) for configuring topics, tone, keyword, and audience.
- Human-in-the-loop review system: Approve, Reject, or Request Changes directly from the interface.
- One-click export to HTML.

## Setup and Usage
1. Ensure your `.env` file contains your `GEMINI_API_KEY` and `TAVILY_API_KEY`.
2. Activate your virtual environment.
3. Run the Streamlit app:
   ```bash
   streamlit run content_creation/app.py
   ```
