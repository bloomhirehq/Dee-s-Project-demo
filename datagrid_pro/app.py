import os
import json
import csv
import io
import webbrowser
import threading
from pathlib import Path
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ── In-memory state ──────────────────────────────────────────────
state = {
    "file_path": None,   # absolute path of the loaded file
    "file_ext":  None,   # json | csv | xlsx
    "data":      [],     # list of dicts (rows)
    "columns":   [],     # ordered column names
}

# ── Optional: openpyxl / pandas for xlsx ─────────────────────────
try:
    import openpyxl
    XLSX_OK = True
except ImportError:
    XLSX_OK = False

try:
    import pandas as pd
    PANDAS_OK = True
except ImportError:
    PANDAS_OK = False


# ─────────────────────────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


# ── Load file from disk ──────────────────────────────────────────
@app.route("/api/load", methods=["POST"])
def api_load():
    body = request.get_json()
    path = body.get("path", "").strip()
    if not path:
        return jsonify({"error": "No path provided"}), 400
    if not os.path.isfile(path):
        return jsonify({"error": f"File not found: {path}"}), 404

    ext = Path(path).suffix.lower().lstrip(".")
    if ext == "xls":
        ext = "xlsx"

    try:
        rows, columns = read_file(path, ext)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    state["file_path"] = path
    state["file_ext"]  = ext
    state["data"]      = rows
    state["columns"]   = columns

    return jsonify({"rows": rows, "columns": columns, "file_path": path, "ext": ext})


# ── Save changes back to the original file ───────────────────────
@app.route("/api/save", methods=["POST"])
def api_save():
    if not state["file_path"]:
        return jsonify({"error": "No file loaded"}), 400

    body    = request.get_json()
    rows    = body.get("rows", state["data"])
    columns = body.get("columns", state["columns"])
    path    = state["file_path"]
    ext     = state["file_ext"]

    try:
        write_file(path, ext, rows, columns)
        state["data"]    = rows
        state["columns"] = columns
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    return jsonify({"ok": True, "path": path})


# ── Upload a new file via browser file picker ────────────────────
@app.route("/api/upload", methods=["POST"])
def api_upload():
    f = request.files.get("file")
    if not f:
        return jsonify({"error": "No file"}), 400

    ext = Path(f.filename).suffix.lower().lstrip(".")
    if ext == "xls":
        ext = "xlsx"

    # Save to a temp location next to CWD so user can see it
    save_dir = Path.cwd()
    save_path = save_dir / f.filename
    f.save(str(save_path))

    try:
        rows, columns = read_file(str(save_path), ext)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    state["file_path"] = str(save_path)
    state["file_ext"]  = ext
    state["data"]      = rows
    state["columns"]   = columns

    return jsonify({"rows": rows, "columns": columns,
                    "file_path": str(save_path), "ext": ext})

# ── Browse via native macOS dialog ───────────────────────────────
@app.route("/api/browse", methods=["GET"])
def api_browse():
    import subprocess
    try:
        script = 'POSIX path of (choose file with prompt "Select data file:")'
        out = subprocess.check_output(['osascript', '-e', script])
        path = out.decode('utf-8').strip()
        if path:
            return jsonify({"path": path})
        return jsonify({"error": "No file selected"})
    except subprocess.CalledProcessError:
        return jsonify({"error": "Dialog cancelled"})


# ── Current state ────────────────────────────────────────────────
@app.route("/api/state")
def api_state():
    return jsonify({
        "file_path": state["file_path"],
        "ext":       state["file_ext"],
        "columns":   state["columns"],
        "rows":      state["data"],
    })


# ─────────────────────────────────────────────────────────────────
# File I/O helpers
# ─────────────────────────────────────────────────────────────────

def read_file(path, ext):
    if ext == "json":
        with open(path, "r", encoding="utf-8") as fh:
            raw = json.load(fh)
        if isinstance(raw, dict):
            raw = [raw]
        if not raw:
            return [], []
        columns = list(raw[0].keys())
        rows = [dict(r) for r in raw]

    elif ext == "csv":
        rows, columns = [], []
        with open(path, newline="", encoding="utf-8-sig") as fh:
            reader = csv.DictReader(fh)
            columns = list(reader.fieldnames or [])
            for row in reader:
                rows.append(dict(row))

    elif ext == "xlsx":
        if PANDAS_OK:
            df = pd.read_excel(path, dtype=str).fillna("")
            columns = list(df.columns)
            rows = df.to_dict(orient="records")
        elif XLSX_OK:
            wb = openpyxl.load_workbook(path, data_only=True)
            ws = wb.active
            headers = [cell.value for cell in next(ws.iter_rows(max_row=1))]
            columns = [str(h) for h in headers]
            rows = []
            for r in ws.iter_rows(min_row=2, values_only=True):
                rows.append({columns[i]: ("" if v is None else str(v)) for i, v in enumerate(r)})
        else:
            raise RuntimeError("Install pandas or openpyxl to read XLSX files:\n  pip install pandas openpyxl")
    else:
        raise ValueError(f"Unsupported extension: {ext}")

    # Ensure Status column exists
    if "Status" not in columns:
        columns.append("Status")
    for row in rows:
        row.setdefault("Status", "Pending")

    return rows, columns


def write_file(path, ext, rows, columns):
    # Strip internal _id before saving
    clean_cols = [c for c in columns if c != "_id"]
    clean_rows = [{c: row.get(c, "") for c in clean_cols} for row in rows]

    if ext == "json":
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(clean_rows, fh, indent=2, ensure_ascii=False)

    elif ext == "csv":
        with open(path, "w", newline="", encoding="utf-8-sig") as fh:
            writer = csv.DictWriter(fh, fieldnames=clean_cols)
            writer.writeheader()
            writer.writerows(clean_rows)

    elif ext == "xlsx":
        if PANDAS_OK:
            df = pd.DataFrame(clean_rows, columns=clean_cols)
            df.to_excel(path, index=False)
        elif XLSX_OK:
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.append(clean_cols)
            for row in clean_rows:
                ws.append([row.get(c, "") for c in clean_cols])
            wb.save(path)
        else:
            raise RuntimeError("Install pandas or openpyxl to write XLSX files:\n  pip install pandas openpyxl")


# ─────────────────────────────────────────────────────────────────
# Launch
# ─────────────────────────────────────────────────────────────────

def open_browser():
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == "__main__":
    print("\n  ⚡ DataGrid Pro — Flask Edition")
    print("  ─────────────────────────────────")
    print("  Open:  http://127.0.0.1:5000")
    print("  Stop:  Ctrl + C\n")
    threading.Timer(1.2, open_browser).start()
    app.run(debug=False, port=5000)
