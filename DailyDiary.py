import os # Used to navigate the operating system and files/directories

if not os.path.exists('DailyDiary'):
    os.makedirs('DailyDiary')
    print('Directory created.')

def writeEntry():
    userText = input('\nHow are you feeling today?\n')
    while True:
        file = input('\nWhat would you like to name this entry? ')
        filename = f'DailyDiary/{file}.txt'
        if os.path.exists(f'DailyDiary/{file}.txt'):
            print('\nThis entry name is already used, try another. ')
        else:
            break

    with open(filename, 'w') as file:
        file.write(userText)
    print(f'\nEntry saved as {filename}.')

def findEntry():
    print('\n')
    entries = os.listdir('DailyDiary')
    entries.sort()
    if entries:
        for entry in entries:
            print(entry)
    else:
        print('No entries exist!')

def readEntry(entry):
    file = f'DailyDiary/{entry}'
    try:
        with open(file, 'r') as file:
            print(file.read())
    except FileNotFoundError:
        print('Entry was not found.')

def deleteEntry(entry):
    file = f'DailyDiary/{entry}'
    try:
        os.remove(file)
        print(f'\nEntry {entry} was deleted.')
    except FileNotFoundError:
        print('Entry was not found.')

def updateEntry(entry):
    file = f'DailyDiary/{entry}'
    try:
        with open(file, 'a') as file:
            userText = input('What else is going on? ')
            file.write('\n' + userText)
        print(f'Entry {entry} has been updated.')
    except FileNotFoundError:
        print('Entry was not found.')

def title():
    print(r"""    ____          _  __          ____   _                    
   / __ \ ____ _ (_)/ /__  __   / __ \ (_)____ _ _____ __  __
  / / / // __ `// // // / / /  / / / // // __ `// ___// / / /
 / /_/ // /_/ // // // /_/ /  / /_/ // // /_/ // /   / /_/ / 
/_____/ \__,_//_//_/ \__, /  /_____//_/ \__,_//_/    \__, /  
                    /____/                          /____/   """)

def userInput():
    print('\nWhat would you like to do today?')
    print('To create a new entry, input 1,')
    print('To read an old entry, input 2,')
    print('To update an old entry, input 3,')
    print('To view all entries, input 4,')
    print('To delete an entry, input 5,')
    print('To exit, input 0.')
    try:
        return int(input(''))
    except Exception:
        return 6

if __name__ == '__main__':
    title()
    choice = userInput()
    
    while choice != 0:
        if choice == 1:
            writeEntry()
        elif choice == 2:
            entry = input('Please input the name of the entry you would you like to read: ')
            readEntry(entry)
        elif choice == 3:
            entry = input('Please input the name of the entry you would you like to update: ')
            updateEntry(entry)
        elif choice == 4:
            findEntry()
        elif choice == 5:
            entry = input('Please input the name of the entry you would you like to delete: ')
            deleteEntry(entry)
        else:
            print('Invalid input.')
        
        print('\n')
        title()
        choice = userInput()
    
    print('Bye for now!')