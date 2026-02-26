import tkinter as tk

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.geometry("600x400")
        self.configure(bg="#f0f0f0")

        self.create_top_menu()

    def create_top_menu(self):
        # Top bar
        topbar = tk.Frame(self, height=30)
        topbar.pack(fill="x")

        # -------- FILE MENU BUTTON --------
        file_btn = tk.Menubutton(
            topbar,
            text="File",
            # bg="#2b2b2b",
            fg="black",
            activebackground="#444",
            activeforeground="white",
            relief="flat"
        )
        file_btn.pack(side="left", padx=5, pady=2)

        file_menu = tk.Menu(file_btn, tearoff=0)
        file_menu.add_command(label="New")
        file_menu.add_command(label="Open")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.quit)

        file_btn.config(menu=file_menu)

        # -------- EDIT MENU BUTTON --------
        edit_btn = tk.Menubutton(
            topbar,
            text="Edit",
            bg="#2b2b2b",
            fg="white",
            activebackground="#444",
            relief="flat"
        )
        edit_btn.pack(side="left", padx=5, pady=2)

        edit_menu = tk.Menu(edit_btn, tearoff=0)
        edit_menu.add_command(label="Undo")
        edit_menu.add_command(label="Cut")
        edit_menu.add_command(label="Copy")

        edit_btn.config(menu=edit_menu)


App().mainloop()