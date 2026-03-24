# CLI Note Taker

A command-line note-taking application built with Python. This program allows you to add, view, delete, and save notes using a local JSON file (`notes.txt`).

---

## Features

- Add notes with a title and content
- View all notes in a numbered list
- Delete notes by number
- Persistent storage: notes are saved to `notes.txt` and loaded automatically

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/d34thwish/python_note_taker.git
```

2. Navigate to the project folder:

```bash
cd python_note_taker
```

3. Ensure Python 3 is installed:

```bash
python3 --version
```

---

## Usage

Run the program in your terminal:

```bash
python3 note_taker.py
```

You will see a menu:

```
1. View notes
2. Add note
3. Delete note
4. Quit
```

- Enter the number corresponding to the action you want.
- Notes are saved automatically when quitting.

---

## File Structure

- `note_taker.py` – main Python script
- `notes.txt` – JSON file storing notes

---

## Future Improvements

- Edit existing notes
- Search notes by keyword
- Improve input validation
- Add categories or tags for notes

---

## License

This project is open-source under the MIT License.
