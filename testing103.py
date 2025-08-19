import tkinter as tk
from contextlib import nullcontext
from tkinter import ttk

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Multi-Page App")
        self.geometry("500x500")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_propagate(False)

        self.frames = {}
        for F in (Page1, Page2, Page3):  # Use class references, not strings
            frame = F(self)
            self.frames[F.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("Page1")

    def show_frame(self, pagename):
        self.frames[pagename].tkraise()

class Page1(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.configure(bg="purple")
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_propagate(False)

        self.label1 = tk.Label(self, text="This is Page 1", fg="yellow", bg="purple")
        self.label1.grid(sticky="nw")

        self.nextpage_frame = tk.Frame(self, bg="yellow")
        self.nextpage_frame.grid(row=0, column=1, sticky="nsew")
        self.nextpage_frame.grid_propagate(False)

        self.nextpagebutton = tk.Button(self.nextpage_frame, text="Next Page 2", command=lambda: master.show_frame("Page2"))
        self.nextpagebutton.grid(row=0, column=0, sticky="ne")

class Page2(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_propagate(False)

        self.leftframe = tk.Frame(self, bg="yellow")
        self.leftframe.grid(row=0,column=0, sticky="nsew")
        self.leftframe.grid_propagate(False)

        self.use_this_text = "Entry 1 Page 2"
        self.entry1 = tk.Entry(self.leftframe)
        self.entry1.insert(0, self.use_this_text)
        self.entry1.grid(row=0, column=0,sticky="nw")

        self.button1 = tk.Button(self.leftframe, text="Make this a label", command=self.change_to_label)
        self.button1.grid(row=1, column=0,sticky="nw")

        self.nextpage_frame = tk.Frame(self, bg="red")
        self.nextpage_frame.grid(row=0, column=1,sticky="nsew")
        self.nextpage_frame.grid_propagate(False)

        self.nextpagebutton = tk.Button(self.nextpage_frame, text="Next Page 3",
                                        command=lambda: master.show_frame("Page3"))
        self.nextpagebutton.grid(row=0, column=0, sticky="nw")

    def change_to_label(self):
        self.use_this_text = self.entry1.get()

        self.entry1.grid_forget()
        self.button1.grid_forget()
        self.entry1 = tk.Label(self.leftframe, text=self.use_this_text)
        self.entry1.grid(row=0, column=0,sticky="nw")

        self.button1 = tk.Button(self.leftframe, text="Make this an entry", command=self.change_to_entry)
        self.button1.grid(row=1, column=0,sticky="nw")

    def change_to_entry(self):
        self.entry1.grid_forget()
        self.button1.grid_forget()

        self.entry1 = tk.Entry(self.leftframe, fg="black", bg="white")
        self.entry1.insert(0, self.use_this_text)
        self.entry1.grid(row=0, column=0,sticky="nw")

        #self.entry1.focus_set() <-- this makes the entry enter the 'user' state
        self.entry1.update_idletasks()

        self.button1 = tk.Button(self.leftframe, text="Make this a label", command=self.change_to_label)
        self.button1.grid(row=1, column=0,sticky="nw")

class Page3(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_propagate(False)

        self.page3frame = tk.Frame(self, bg="white")
        self.page3frame.grid(row=0,column=0,sticky="nsew")
        self.page3frame.grid_propagate(False)

        self.hide_done = tk.BooleanVar()
        self.checkbox1 = tk.Checkbutton(self.page3frame, text="Hide Done", variable=self.hide_done, command=self.check_complete_box)
        self.checkbox1.grid(row=0,column=0,sticky="nw")

        self.nextpage_frame = tk.Frame(self, bg="black")
        self.nextpage_frame.grid(row=0, column=1, sticky="nsew")
        #self.nextpage_frame.grid_propagate(False)
        self.nextpagebutton = tk.Button(self.nextpage_frame, text="Next Page 1",
                                        command=lambda: master.show_frame("Page1"))
        self.nextpagebutton.grid(row=0, column=0,sticky="nw")

        self.complete_frame= tk.Frame(self, bg="pink")
        self.complete_frame.grid(row=1, column=0, sticky="nsew")
        self.complete_frame.grid_propagate(False)

        self.label_complete = tk.Label(self.complete_frame, text="COMPLETE TASKS")
        self.label_complete.grid(row=0, column=0, sticky="nw")

        self.task = tk.Label(self.complete_frame, text=self.checkbox1.cget("text"))


    def check_complete_box(self):
        print("Hide done", self.hide_done.get())
        if (self.hide_done.get() == True):
            print("it's true")
            self.task.grid(row=1, column=0,sticky="nw")

        if (self.hide_done.get() == False):
            print("it's false")
            self.task.grid_forget()

    def create_scrollable_frame(self, root_frame):
        """Creates a scrollable frame within the given root window."""

        main_frame = tk.Frame(root_frame)
        main_frame.pack(fill=tk.BOTH, expand=True)

        canvas = tk.Canvas(main_frame)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=canvas.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        canvas.configure(yscrollcommand=scrollbar.set)

        scrollable_frame = tk.Frame(canvas)
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        return scrollable_frame
MainApp().mainloop()
