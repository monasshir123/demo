# DevTrack reconstructed source (Flask + SQLite)

This is a reconstructed, runnable source bundle based on the DevTrack project files and feature history available in the conversation/library. It is **not guaranteed to be byte-for-byte identical** to the October 26 version.

## Run on macOS/Linux
1. Extract the ZIP and open the folder in VS Code or Terminal.
2. Create/activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Start:
   ```bash
   python app.py
   ```
4. Visit http://127.0.0.1:5000

Default admin password is `change-me`. To customize before running:
```bash
export DEVTRACK_ADMIN_PASSWORD='your-password'
export DEVTRACK_SECRET_KEY='a-long-random-secret'
```

The database is created automatically as `devtrack.db`. Dashboard, code snippets, session timer, languages, and flow diagrams are stored locally in SQLite.

## Flow editor
- Start/End, Process, Decision, Input/Output shapes
- Click to place; drag to move; double-click shape text to edit
- Notes are editable directly
- Color picker, delete selected, clear, zoom
- Curved arrows connect shapes in order
- Pencil drawing mode, JSON export, browser Print / Save as PDF
- Save/load diagrams using SQLite

## Important
Use this as a local personal project. Change the default password and secret before exposing it online. This reconstruction uses a simplified frontend and may not contain every feature from the original saved project.
