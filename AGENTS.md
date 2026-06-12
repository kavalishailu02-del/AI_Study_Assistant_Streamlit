# AI Study Assistant — Agent Guidance

## Purpose
This file helps AI coding agents understand the repository layout, runtime behavior, and key conventions so they can make productive code changes without guessing the architecture.

## Repository structure
- `app.py`: Streamlit entrypoint and navigation menu.
- `frontend/`: Streamlit UI components only.
- `backend/`: domain logic, prompt generation, PDF processing, embedding storage, and OpenAI/Chroma integration.
- `chroma_db/`: persistence directory for Chroma embeddings when running locally.
- `.env`: environment file for `OPENAI_API_KEY`.

## Important behavior
- The app is a single-page Streamlit app. `app.py` imports each `frontend` UI function and routes feature selection through a sidebar.
- User actions are currently stubbed in the UI: buttons are created and returned, but the app does not yet wire frontend inputs to backend outputs in all paths.
- The backend uses `langchain_openai.ChatOpenAI` and `langchain_community.vectorstores.Chroma`.
- `backend/config.py` loads `OPENAI_API_KEY` via `dotenv`, but backend modules do not import `config.py` directly; environment variables must be available at runtime.
- `backend/vector_store.py` persists embeddings to `chroma_db` and loads them again from the same directory.

## Run and development notes
- Primary launch command: `streamlit run app.py`
- On Windows, activate the environment with `venv\Scripts\Activate.ps1` or `venv\Scripts\activate`.
- Ensure `OPENAI_API_KEY` is set in `.env` or the shell before starting Streamlit.
- The repository currently has an empty `requirements.txt`; verify dependencies manually from imports when adding or updating packages.

## Key conventions for agents
- Keep UI components in `frontend/` and business logic in `backend/`.
- Prefer small, reusable backend functions over large monolithic processing blocks.
- Do not assume persistent PDF upload state beyond the current Streamlit session.
- Keep prompt templates in backend modules and avoid hardcoding user-facing text in `app.py`.

## What to watch for
- The project is organized as a lightweight Streamlit prototype. Avoid major architectural rewrites unless explicitly requested.
- `backend/chatbot.py` concatenates retrieved page texts into a single prompt; potential prompt length issues may arise with large PDFs.
- `backend/study_planner.py`, `backend/quiz_generator.py`, and `backend/summarizer.py` all call `ChatOpenAI.invoke` directly with minimal prompt structure. Review prompt safety and expected output format when changing these modules.

## Suggested follow-up customization
- Create a dedicated skill for Streamlit UI patterns and workflow improvements.
- Create a helper instruction file for backend prompt engineering and Chroma persistence conventions.
