import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("My First App")
root.geometry("300x200")  # Width x Height
########################### LABEL ##############################
label = tk.Label(root, text="Hello, world!")
label.pack()
########################## BUTTON ###############################
def say_hello():
    print("You clicked the button!")
btn = tk.Button(root, text="Click Me", command=say_hello)
btn.pack()
##################### ENTRY SINGLE INPUT #########################
entry = tk.Entry(root)
entry.pack()
def show_input():
    print(entry.get())
tk.Button(root, text="Submit", command=show_input).pack()
######################### CHECKBOX ################################
var = tk.BooleanVar()
check = tk.Checkbutton(root, text="Done?", variable=var)
check.pack()
def check_status():
    print("Checked!" if var.get() else "Not yet")
tk.Button(root, text="Check", command=check_status).pack()
########################### TEXT ##############################
text = tk.Text(root, height=5, width=30)
text.pack()
def get_text():
    print(text.get("1.0", tk.END))  # From line 1, char 0 to end
tk.Button(root, text="Read Text", command=get_text).pack()
########################### LISTBOX ##############################
listbox = tk.Listbox(root)
for item in ["Task 1", "Task 2", "Task 3"]:
    listbox.insert(tk.END, item)
listbox.pack()
def selected_task():
    print(listbox.get(listbox.curselection()))
tk.Button(root, text="Get Selected", command=selected_task).pack()
########################### STACK (pack) ##############################
label.pack(side="top")
btn.pack(side="bottom")
########################### TABLE LAYOUT ##############################
'''
?label.grid(row=0, column=0)
?btn.grid(row=0, column=1)
'''
########################### FILE DIALOG ##############################
from tkinter import filedialog
def open_file():
    file_path = filedialog.askopenfilename()
    with open(file_path, "r") as f:
        content = f.read()
        print(content)
########################### SAVE FILES ##############################
def save_text():
    with open("my_tasks.txt", "w") as f:
        f.write(text.get("1.0", tk.END))
########################### MESSAGEBOX ##############################
from tkinter import messagebox
messagebox.showinfo("Congrats!", "All tasks done!")
messagebox.showwarning("Careful!", "You missed a task.")
messagebox.showerror("Oops!", "File not found.")
########################### TESTING ##############################
tasks = ["Brush teeth", "Do homework", "Drink water"]
vars = []
for task in tasks:
    var = tk.BooleanVar()
    cb = tk.Checkbutton(root, text=task, variable=var)
    cb.pack()
    vars.append((task, var))
def show_completed():
    for task, var in vars:
        if var.get():
            print(f"Completed: {task}")
tk.Button(root, text="Check Progress", command=show_completed).pack()
# Run the app
root.mainloop()