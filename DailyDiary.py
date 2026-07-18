import tkinter as tk
import ttkbootstrap as ttk
from tkinter import filedialog
import os

os.makedirs("DailyDiary", exist_ok=True)
currentFile = None

# window
window = ttk.Window(themename='journal')
window.title('DailyDiary')
window.geometry('1280x720')
# window.iconbitmap(...)

style = ttk.Style()
style.configure('home.TButton', font=('Raleway 20'))
style.configure('menu.TButton', font=('Raleway 12'))

# functions
def writeEntry():
    homeFrame.pack_forget()
    editFrame.pack_forget()
    readFrame.pack_forget()
    writeFrame.pack(fill='both', expand=True)

def readEntry():
    homeFrame.pack_forget()
    writeFrame.pack_forget()
    editFrame.pack_forget()
    readFrame.pack(fill='both', expand=True)

def editEntry():
    homeFrame.pack_forget()
    writeFrame.pack_forget()
    readFrame.pack_forget()
    editFrame.pack(fill='both', expand=True)

def readLoad(event):
    userSelection = readListBox.curselection()
    if userSelection:
        filename = readListBox.get(userSelection[0])
        with open(f'DailyDiary/{filename}', 'r') as file:
            entry = file.read()
        readTextBox.config(state='normal')
        readTextBox.delete('1.0', tk.END)
        readTextBox.insert('1.0', entry)
        readTextBox.config(state='disabled')

def editLoad(event):
    global currentFile
    userSelection = listbox.curselection()
    if userSelection:
        currentFile = listbox.get(userSelection[0])
        with open(f'DailyDiary/{currentFile}', 'r') as file:
            entry = file.read()
        editTextBox.delete('1.0', tk.END)
        editTextBox.insert('1.0', entry)

def Home():
    writeFrame.pack_forget()
    readFrame.pack_forget()
    editFrame.pack_forget()
    homeFrame.pack(fill='both', expand=True)

def Save():
    filename = filedialog.asksaveasfilename(initialfile='New Entry',
                                            initialdir='DailyDiary', 
                                            defaultextension='.txt', 
                                            filetypes=[('Text Files', '*.txt')])
    userText = textBox.get('1.0', tk.END)
    if filename:
        with open(filename, 'w') as file:
            file.write(userText)
        Refresh()

def saveEdit():
    if currentFile:
        edit = editTextBox.get('1.0', tk.END)
        with open(f'DailyDiary/{currentFile}', 'w') as file:
            file.write(edit)
        Refresh()

def Refresh():
    listbox.delete(0, tk.END)
    readListBox.delete(0, tk.END)

    for file in os.listdir('DailyDiary'):
        if file.endswith('.txt'):
            listbox.insert(tk.END, file)
            readListBox.insert(tk.END, file)

# home frame
homeFrame = ttk.Frame(window)
homeFrame.pack(fill='both', expand=True)

title_label = ttk.Label(homeFrame, text="DailyDiary", font='Mileast 65')
title_label.pack(pady=20)

write = ttk.Button(homeFrame, text='Write an entry', style='home.TButton', command=writeEntry)
read = ttk.Button(homeFrame, text='Read an entry', style='home.TButton', command=readEntry)
edit = ttk.Button(homeFrame, text='Edit an entry', style='home.TButton', command=editEntry)
quit = ttk.Button(homeFrame, text='Quit', style='home.TButton', command=window.destroy)
write.pack()
read.pack(pady=20)
edit.pack()
quit.pack(pady=20)

# write frame
writeFrame = ttk.Frame(window)

writeFrame.rowconfigure(2, weight=1)
writeFrame.columnconfigure(0, weight=1)
writeFrame.columnconfigure(1, weight=1)

title = ttk.Label(writeFrame, text="DailyDiary", font='LexendBold 24')
title.grid(row=0, column=0, columnspan=2, pady=5)

prompt = ttk.Label(writeFrame, text="How are you feeling today?", font='LexendBold 12')
prompt.grid(row=1, column=0, columnspan=2, pady=5)

textBox = tk.Text(writeFrame)
textBox.grid(row=2, column=0, columnspan=2, sticky='nsew', padx=10, pady=10)

backButton = ttk.Button(writeFrame, text="Back", style='menu.TButton', command=Home)
backButton.grid(row=3, column=0, pady=10)

saveButton = ttk.Button(writeFrame, text="Save", style='menu.TButton', command=Save)
saveButton.grid(row=3, column=1, pady=10)

# read frame
readFrame = ttk.Frame(window)
readListBox = tk.Listbox(readFrame)

readTextBox = tk.Text(readFrame)
readTextBox.pack(side='right', fill='both', expand=True)

readListBox.bind('<<ListboxSelect>>', readLoad)

readBack = ttk.Button(readFrame, text='Back', style='menu.TButton', command=Home)
readBack.pack()

for file in os.listdir('DailyDiary'):
    if file.endswith('.txt'):
        readListBox.insert(tk.END, file)
readListBox.pack(side='left', fill='y')

# edit frame
editFrame = ttk.Frame(window)
listbox = tk.Listbox(editFrame)

editTextBox = tk.Text(editFrame)
editTextBox.pack(side='right', fill='both', expand=True)

listbox.bind('<<ListboxSelect>>', editLoad)

editBack = ttk.Button(editFrame, text='Back', style='menu.TButton', command=Home)
editBack.pack(side='bottom', pady=5)

editSave = ttk.Button(editFrame, text='Save', style='home.TButton', command=saveEdit)
editSave.pack(side='bottom', pady=5)

for file in os.listdir('DailyDiary'):
    if file.endswith('.txt'):
        listbox.insert(tk.END, file)
listbox.pack(side='left', fill='y')

# menu
menu = tk.Menu(window)
fileMenu = tk.Menu(menu, tearoff=False)
fileMenu.add_command(label='Write', command=writeEntry)
fileMenu.add_command(label='Read', command=readEntry)
fileMenu.add_command(label='Edit', command=editEntry)
menu.add_cascade(label= 'File', menu=fileMenu)
window.configure(menu=menu)

# run
window.mainloop()