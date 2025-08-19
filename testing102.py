import tkinter as tk

class MainFrame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("testing102")
        self.geometry("500x500")

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.widget = tk.Frame(self, bg="pink", height=500, width=500)
        self.widget.grid(row=0, column=0, sticky="nsew")
        self.widget.grid_propagate(False)

        self.widget2 = tk.Frame(self, bg="blue",height=500, width=500)
        self.widget2.grid(row=0, column=1, sticky="nsew")
        self.widget2.grid_propagate(False)

        label1 = tk.Label(self.widget, text="This is widget 1", bg="pink", fg="green")
        label1.grid()
        button1 = tk.Button(self.widget, text="Hide widget 1", command=self.hide_widget1)
        button1.grid()

        label2 = tk.Label(self.widget2, text="This is widget 2", bg="blue", fg="yellow")
        label2.grid()
        self.button2 = tk.Button(self.widget2, text="Show widget 1", command=self.show_widget1)


    def hide_widget1(self):
        self.widget.grid_forget()
        self.grid_columnconfigure(0, weight=0)  # Collapse column 0
        self.grid_columnconfigure(1, weight=1)  # Let right frame take full space
        self.button2.grid()


    def show_widget1(self):
        self.widget.grid(row=0, column=0, sticky="nsew")  # Put it back
        self.widget.grid_propagate(False)

        self.grid_columnconfigure(0, weight=1)  # Equal space again
        self.grid_columnconfigure(1, weight=1)
        self.button2.grid_forget()

MainFrame().mainloop()