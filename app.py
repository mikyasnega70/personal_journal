from utils.database import add_note, create, list_note, edit_note, delete_note, mark_note
CHOICE = '''

- 'a' to add new book
- 'l' to list all books
- 'e' to edit notes
- 'd' to delete notes
- 'm' to mark as important note
- 'q' to quit
'''

operations= {
    'a':add_note,
    'l':list_note,
    'e':edit_note,
    'd':delete_note,
    'm':mark_note
}

def menu():
    create()
    user_input = input(CHOICE)
    while user_input != 'q':
        if user_input in operations:
            operation = operations[user_input]
            operation()
            user_input = input(CHOICE)
        else:
            print('unknown command')
            user_input = input(CHOICE)

menu()