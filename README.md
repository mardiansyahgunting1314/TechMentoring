# TechMentoring

Structured mentoring materials and exercises for technical sessions (Python, data handling, security log analysis).

## Requirements

- Python 3.9+
- See `requirements.txt` for Python dependencies.

## Setup

1. Clone the repository.
2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. For any config that must stay private (e.g. keys, endpoints), copy `.env.example` to `.env`, fill in values locally, and **do not commit** `.env`. The repository does not contain authorization data, API addresses, or secrets.

## Project layout

- `1_1_session` – Asset inventory and vulnerability scan tasks
- `1_2_session` – Log practice and analysis
- `1_3_session` – Task assignments and demos (singular/plural data)
- `1_4_session` – Vulnerability scan demos
- `2_1_session` – List exercises
- `2_2-session` – Session exercises

The data generator scripts each define one small generator class and write their CSV files to the current directory.

Run scripts from the directory that contains the script or adjust paths as needed.

## Security

- Do not commit `.env`, keys, tokens, or real API/base URLs.
- Use `.env` (ignored by git) for local configuration; see `.env.example` for variable names only.
- Large or sensitive files are excluded via `.gitignore`; add patterns there if you generate new binary or secret files.

## License

Use and adapt for mentoring and learning only. No warranty.
