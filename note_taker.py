import json

def load_notes():
    try:
        with open("notes.txt", "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


notes = load_notes()

def delete_note(notes):
    view_notes(notes)
    idx = int(input("Insert note number to delete: "))- 1
    if 0 <= idx < len(notes):
        removed = notes.pop(idx)
        print(f"{removed['title']} was removed")

def view_notes(notes):
    if not notes:
        print("No notes yet.")
        return
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note['title']}: {note['content']}")

def save_notes(notes):
    with open("notes.txt", "w") as f:
        json.dump(notes, f, indent=4)

def add_note(notes):
    title = input("Insert title: ")
    content = input("inset content: ")
    note = {"title": title, "content":content}
    notes.append(note)

while True:
    print("\n1. View notes \n2. Add note \n3. Delete note \n4. Quit")
    choice = int(input("Please make a choice: "))
    if choice == 1:
        view_notes(notes)
    elif choice == 2:
        add_note(notes)
    elif choice == 3:
        delete_note(notes)
    elif choice == 4:
        print("Notes saved, goodbye.")
        break
    else:
        print("Invalid choice")

save_notes(notes)