# KisanLink Live SIH Demo

This demo is a Python-only, self-contained prototype for a farmer-to-buyer marketplace. It includes:

- a local Python HTTP API with an embedded historical dataset
- a standard-library linear regression fallback and optional scikit-learn training path
- a polished responsive dashboard in a single HTML file

## Run locally

From the repository root:

```bash
cd "D:\PYTHON code 3rd sem.worktrees\kisanlink-technical-architecture-overview"
python "kisanlink_demo/app.py"
```

Then open:

```text
http://127.0.0.1:8000
```

## Demo flow

1. Open the page and use the form to list produce details.
2. Click "Predict price" or "Use sample harvest" to trigger the local model and refresh the fair-price signal.
3. Review nearby buyer matches and click "Send offer" to create a live order update in the activity feed.
4. Refresh the app or restart the server to reset the in-memory demo state.

## Files

- `kisanlink_demo/app.py` — HTTP API and balanced pricing model
- `kisanlink_demo/index.html` — dashboard frontend
- `kisanlink_demo/requirements.txt` — optional sklearn dependency

## Notes

- The app works without scikit-learn by using an equivalent standard-library ordinary least squares implementation.
- The backend stores only in-memory demo data and no secrets.
- This is designed for SIH judge demos and local validation only.
