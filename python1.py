import tkinter as tk
from tkinter import *
from tkinter.filedialog import *
from tkinter.messagebox import *
import os


class Notepad:

    def __init__(self, width=600, height=400):
        self.root = Tk()
        self.root.title("Untitled - Notepad")

        self.file = None

        # Window size
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        x = int((screen_w - width) / 2)
        y = int((screen_h - height) / 2)

        self.root.geometry(f"{width}x{height}+{x}+{y}")

        # Text area
        self.text_area = Text(self.root, font=("Consolas", 12))
        self.text_area.grid(sticky=N + S + E + W)

        # Scrollbar
        scroll = Scrollbar(self.text_area)
        scroll.pack(side=RIGHT, fill=Y)
        scroll.config(command=self.text_area.yview)
        self.text_area.config(yscrollcommand=scroll.set)

        # Configure expansion
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # Menu bar
        menu_bar = Menu(self.root)
        self.root.config(menu=menu_bar)

        # File menu
        file_menu = Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="New", command=self.new_file)
        file_menu.add_command(label="Open", command=self.open_file)
        file_menu.add_command(label="Save", command=self.save_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menu_bar.add_cascade(label="File", menu=file_menu)

        # Edit menu
        edit_menu = Menu(menu_bar, tearoff=0)
        edit_menu.add_command(label="Cut", command=lambda: self.text_area.event_generate("<<Cut>>"))
        edit_menu.add_command(label="Copy", command=lambda: self.text_area.event_generate("<<Copy>>"))
        edit_menu.add_command(label="Paste", command=lambda: self.text_area.event_generate("<<Paste>>"))
        menu_bar.add_cascade(label="Edit", menu=edit_menu)

        # Help menu
        help_menu = Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="About Notepad", command=self.show_about)
        menu_bar.add_cascade(label="Help", menu=help_menu)

    # ------- Functions -------- #

    def show_about(self):
        showinfo("About", "Simple Notepad by ChatGPT")

    def new_file(self):
        self.root.title("Untitled - Notepad")
        self.file = None
        self.text_area.delete(1.0, END)

    def open_file(self):
        filename = askopenfilename(
            defaultextension=".txt",
            filetypes=[("Text Documents", "*.txt"), ("All Files", "*.*")]
        )
        if filename:
            self.file = filename
            self.root.title(os.path.basename(filename) + " - Notepad")
            self.text_area.delete(1.0, END)

            with open(filename, "r") as f:
                self.text_area.insert(1.0, f.read())

    def save_file(self):
        if not self.file:
            filename = asksaveasfilename(
                initialfile="Untitled.txt",
                defaultextension=".txt",
                filetypes=[("Text Documents", "*.txt"), ("All Files", "*.*")]
            )
            if not filename:
                return
            self.file = filename

        with open(self.file, "w") as f:
            f.write(self.text_area.get(1.0, END))

        self.root.title(os.path.basename(self.file) + " - Notepad")

    def run(self):
        self.root.mainloop()


# Run App
if __name__ == "__main__":
    Notepad(600, 400).run()
