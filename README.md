# Flash Cards

Flash Cards is a desktop vocabulary application for learning German. It presents words on a flash-card-style canvas, lets you reveal definitions, listen to pronunciation, categorize entries, filter study sessions, and maintain records in a SQLite database.

<p align="center">
  <img src="ui.png" alt="Flash Cards interface" width="420">
</p>

## Features

- Add vocabulary with a word, definition, word type, comment, and reference link.
- Edit or delete existing cards.
- Browse cards with Previous and Next controls.
- Flip a card between the word and its definition.
- Play German or English text through the system text-to-speech voices.
- Open a card's saved web link in the default browser.
- Filter cards by word type and creation date range.
- View, filter, select, edit, or delete cards from a scrollable database window.
- Create, import, and export SQLite database files.
- Shuffle cards at the start of a study collection.
- Package the application as a standalone Windows executable.

## Technology Stack

| Technology | Used for |
| --- | --- |
| Python 3 | Application logic and data models |
| Tkinter / ttk | Desktop windows, menus, forms, buttons, and widgets |
| `tkcalendar` | Date-entry controls and date filtering |
| SQLite | Persistent vocabulary storage |
| `sqlite3` | Database connection, queries, and transactions |
| `pyttsx3` | Offline text-to-speech with selected system voices |
| `webbrowser` | Opening reference links |
| PyInstaller | Building a standalone executable |

## Project Structure

```text
flashcards/
├── main.py             # Tkinter application windows and user commands
├── database.py         # SQLite schema and CRUD/query operations
├── dictionary.py       # Word model and randomized card collections
├── build.py            # PyInstaller build command
├── main.spec           # Generated PyInstaller specification
├── utils.py            # Experimental database merge utilities
├── backups/            # Example/importable SQLite database files
├── build/              # PyInstaller build artifacts
├── dist/main.exe       # Packaged Windows executable
└── ui.png              # Application screenshot
```

## Getting Started

### Requirements

- Windows
- Python 3.10 or later
- `pip`

### Installation

Clone the repository and install the Python dependencies:

```powershell
git clone https://github.com/mansooralodhi/flashcards.git
cd flashcards
python -m pip install --upgrade pip
python -m pip install pyttsx3 tkcalendar
```

### Run the Application

```powershell
python main.py
```

Tkinter is included with most standard Python installations on Windows. If your Python installation does not provide it, reinstall Python with the Tkinter option enabled.

### Open or Create a Database

1. Start the application.
2. Open **Database > Create Database** to create a new SQLite file.
3. Use **Add** to create cards.
4. Use **Database > Import Database** to open an existing `.sql` or SQLite database file.
5. Use **Database > Export Database** to copy the active database.

The database contains a `DICTIONARY` table with these fields:

- `ID`
- `WORD`
- `DEFINITION`
- `TYPE`
- `COMMENT`
- `WEBLINK`
- `CREATED_AT`

Although database files are commonly created with a `.sql` extension, they use SQLite's binary database format.

## Using the Interface

| Control | Purpose |
| --- | --- |
| Add | Create a new card |
| Configure | Filter cards by type and date range |
| View All | Browse, filter, edit, or delete cards |
| Prev / Next | Move through the shuffled collection |
| Flip | Switch between word and definition |
| Speaker | Read the visible word or definition aloud |
| Link | Open the card's web reference |
| Edit | Modify the current card |

German system voices are selected by matching voice names or IDs containing `de` or `German`. English voices are detected similarly.

## Build a Windows Executable

Install PyInstaller and run the build script:

```powershell
python -m pip install pyinstaller
python build.py
```

The executable is generated in `dist/main.exe`. `main.spec` contains the PyInstaller configuration used to collect the application entry point and create a windowed, single-file build.

## Concepts to Learn from this Project

This repository is a practical introduction to several software-development topics:

- **Object-oriented Tkinter:** `Tk`, `Toplevel`, `Frame`, `Canvas`, and custom widget classes
- **Event-driven programming:** menu commands, button callbacks, window events, and date selections
- **Python desktop layout:** Grid geometry management and scrollable frames
- **SQLite:** schema creation, parameterized SQL, indexes, transactions, joins, and date filtering
- **Python/SQLite adaptation:** converting Python `datetime` values to and from SQLite values
- **Data modeling:** separating `Word`, `Dictionary`, and `Database` responsibilities
- **Data structures:** sequences, indexes, modulo navigation, and in-memory collections
- **Randomization:** shuffling cards for study sessions
- **System integration:** text-to-speech, language voices, file dialogs, and browser links
- **Desktop packaging:** bundling a Python application into a Windows executable

## Possible Improvements

- Fix the active card rendering path in `Canvas.write_text`.
- Add duplicate-word validation.
- Improve the `utils.py` database merge helpers.
- Add automated unit and UI tests.
- Add a `requirements.txt` or modern dependency configuration.
- Add keyboard shortcuts and screen-reader-friendly labels.
- Store unique cards and validate required fields.
- Add card scheduling or spaced repetition.
- Track study progress and success/failure statistics.
- Split the monolithic `main.py` into smaller UI modules.
- Replace print/debug output with logging and user-facing error messages.
