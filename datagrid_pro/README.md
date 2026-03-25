# ⚡ DataGrid Pro — Flask Edition

A local data management dashboard that reads and **saves directly back to your file** on disk.  
Supports JSON, CSV, and XLSX files.

---

## ✅ Features

- Load any JSON / CSV / XLSX file from your disk path
- Edit cells inline (double-click)
- Add / delete rows and columns
- Approve / Reject rows with a Status column
- Filter by search, status, or any column value
- Sort any column
- Toggle column visibility
- **💾 Save — writes changes directly back to the original file**
- Export a copy in any format (JSON / CSV / XLSX)
- Keyboard shortcut: Ctrl+S / Cmd+S to save

---

## 🚀 Setup (one time)

### 1. Make sure Python 3.8+ is installed
```
python --version
```

### 2. Install dependencies
Open a terminal in this folder and run:
```
pip install -r requirements.txt
```

---

## ▶ Run the app

```
python app.py
```

The app will:
- Start a local server at **http://127.0.0.1:5000**
- Automatically open your browser

To stop it, press **Ctrl + C** in the terminal.

---

## 📂 Loading a file

**Option A — Paste the file path:**  
Type or paste the full path to your file in the text box on the dashboard:
- Windows: `C:\Users\YourName\Documents\data.csv`
- Mac/Linux: `/home/yourname/data.json`

**Option B — Upload via browser:**  
Click "Upload File" or drag a file onto the upload zone.  
> Note: uploaded files are saved to the folder where you ran `python app.py`.

---

## 💾 Saving

Click **💾 Save** (or press **Ctrl+S**) to write all changes directly back to the original file path.  
The button turns amber whenever there are unsaved changes.

---

## 📦 Dependencies

| Package   | Purpose                     |
|-----------|-----------------------------|
| flask     | Local web server            |
| pandas    | Read/write XLSX and CSV     |
| openpyxl  | Excel file engine for pandas|
