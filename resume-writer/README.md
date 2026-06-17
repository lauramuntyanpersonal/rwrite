Resume Writer

A small tool to upload a resume PDF, preserve formatting, inject role-specific keywords, cycle optional bullet lists, and export a renamed PDF.

Quick start

1. Create a Python virtualenv and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the local Flask app (development):

```bash
export FLASK_APP=src.app
flask run
```

3. Initialize git and push to GitHub (create a repo first):

```bash
git init
git add .
git commit -m "chore: initial scaffold"
# add remote: git remote add origin https://github.com/<you>/<repo>.git
git branch -M main
git push -u origin main
```

Next steps

- Provide a LinkedIn job description or paste the full job text so the AI can inject keywords.
- Decide interface: `web UI` (recommended) or `CLI`.
- Add GitHub Actions or a script to push each change automatically (requires auth token).
