# Streamlit – Employee Data Viewer & SQLite Database Manager

A beginner-friendly Python project demonstrating how to build interactive web applications with **Streamlit**, display CSV data using **Pandas**, work with images using **OpenCV**, and perform database operations using **SQLite**.

The project contains two separate Streamlit applications:

1. **Employee Data Viewer** (`app.py`)
2. **SQLite Database Manager** (`db.py`)

## Project Structure

```text
streamlit/
├── app.py          # Streamlit employee data viewer
├── db.py           # Streamlit SQLite database demonstration
├── Employ.csv      # Employee dataset
└── Akshat.db       # SQLite database file included in the project
```

> **Image note:** `app.py` refers to an image named `s8ve03ia3ch31.webp`. That image is not included in the supplied ZIP. Add the image to this folder or update the image path in `app.py` before using the image-display feature.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Builds interactive web applications |
| Pandas | Reads and displays CSV data |
| OpenCV (`cv2`) | Loads image files |
| SQLite | Lightweight relational database |
| `sqlite3` | Python interface for SQLite |

## Prerequisites

- Python 3.9 or a compatible newer version
- pip (Python package installer)
- Visual Studio Code or another Python editor

## Installation

### 1. Extract and open the project

Extract `streamlit.zip`, then open the `streamlit` folder in VS Code.

### 2. (Recommended) Create a virtual environment

Open the VS Code terminal in the project folder and run:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.env\Scripts\Activate.ps1
```

If PowerShell blocks script execution, use Command Prompt instead:

```cmd
venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
pip install streamlit pandas opencv-python
```

`sqlite3` is included with Python, so it does not need to be installed separately.

## Application 1: Employee Data Viewer

### File

`app.py`

### What it does

- Reads employee records from `Employ.csv` using Pandas.
- Displays a page title using Streamlit.
- Accepts a user's name through a text input.
- Provides an age slider.
- Displays a greeting and the selected age when a name is entered.
- Displays the employee dataset.
- Loads and displays an image using OpenCV and Streamlit.

### Run the application

Make sure the terminal's current directory is the folder containing `app.py` and `Employ.csv`.

```bash
streamlit run app.py
```

Streamlit will start a local development server and show the application URL in the terminal (usually `http://localhost:8501`).

### Important

The application reads `Employ.csv` and the image using relative paths. Run it from the project folder so these files can be found. The image feature requires the missing `s8ve03ia3ch31.webp` file to be added to the folder.

## Application 2: SQLite Database Manager

### File

`db.py`

### What it does

- Accepts a database name through a Streamlit text input.
- Connects to an SQLite database file named `<database_name>.db`.
- Creates a table with `NAME`, `AGE`, and `CITY` columns.
- Inserts sample employee records.
- Retrieves and displays table records.
- Drops the table after the demonstration.
- Closes the database connection.

### Run the application

```bash
streamlit run db.py
```

Open the local URL shown in the terminal, usually `http://localhost:8501`.

### Database operations demonstrated

| SQL operation | Purpose |
|---|---|
| `CREATE TABLE` | Creates a table |
| `INSERT INTO` | Adds records |
| `SELECT *` | Retrieves records |
| `DROP TABLE` | Deletes the table |

### Important behavior

The current `db.py` script automatically creates the table, inserts hard-coded sample records, displays them, and then drops the table when a database name is entered. Therefore, it is a demonstration of SQLite operations rather than a persistent CRUD interface. The database file may remain, but the table created by this script is removed at the end of the run.

## Running the Applications

Run one application at a time from the `streamlit` project directory:

**Employee viewer:**

```bash
streamlit run app.py
```

**SQLite demonstration:**

```bash
streamlit run db.py
```

To stop a running Streamlit server, press `Ctrl + C` in the terminal.

## Learning Outcomes

By exploring this project, you can practice:

- Creating interactive Python applications with Streamlit.
- Using Streamlit text inputs, sliders, titles, and output elements.
- Reading CSV files with Pandas.
- Loading and displaying images with OpenCV and Streamlit.
- Connecting Python applications to SQLite.
- Executing SQL commands from Python.
- Performing basic database table and record operations.

## Possible Improvements

- Add the missing image asset or provide a fallback when it is unavailable.
- Add search and filtering to the employee data viewer.
- Add forms for inserting, updating, and deleting database records.
- Check whether a table exists before creating it.
- Avoid dropping the table automatically so records persist between runs.
- Use parameterized queries and validate database/table names.
- Add error handling and a `requirements.txt` file.

## Author

**Your Name**

---

*This project is intended for learning Streamlit, Pandas, OpenCV, Python's SQLite integration, and basic SQL operations.*
