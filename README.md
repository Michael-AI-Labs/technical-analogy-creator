# Technical Analogy Creator

## Run

Start the backend from the repo root:

```bash
uv run uvicorn backend.main:app --reload
```

Start the frontend from the repo root in a separate terminal:

```bash
uv run streamlit run frontend/streamlit_app.py
```

The frontend expects the backend at `http://127.0.0.1:8000`.

## Troubleshooting

Start both commands from the repo root. Running the backend from `backend/` is unsupported because the app uses absolute imports under `backend.*`, which can otherwise fail with `ModuleNotFoundError`.
