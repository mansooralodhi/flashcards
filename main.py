
import pyttsx3
import datetime
import shutil
import webbrowser
import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
from tkcalendar import DateEntry
from database import Database
from dictionary import Dictionary, Word


class Canvas(tk.Canvas):

    def __init__(self, parent, width, height):

        super().__init__(parent, bg="#fff3b0")

        self.head = "Welcome"
        self.tail = "Welcome"
        self.comment = ''
        self.is_head = True
        self.config(width=width, height=height)
        self.text = self.create_text(width//2, height//2, text=self.head, font=("Georgia", 10), fill="black", width=width-20, justify="center")
        
    def write_text(self, text, comment = ''):
        full_text = text if not comment else f"{self.head}\n\n{self.comment}"
        self.itemconfig(self.text, text = full_text)

class AddWindow(tk.Toplevel):

    def __init__(self, parent, word: Word = None):

        super().__init__(parent)

        self.title("Add to Dictionary")
        self.geometry("300x300")
        self.word: Word = word
        self.typs: list = Dictionary.types 

        self.widgets()
        self.widgets_layout()
        self.configure_grid()    

    def widgets(self):

        self.lbl_word = tk.Label(self, text="Word")
        self.entry_word = tk.Entry(self, width=20)
        self.lbl_definition = tk.Label(self, text="Definition")
        self.entry_definition = scrolledtext.ScrolledText(self, width=20, height=1) 
        self.lbl_type = tk.Label(self, text="Type:  ")
        self.combo_type = ttk.Combobox(self, values=self.typs, state='readonly', width=17)
        self.lbl_comment = tk.Label(self, text="Command:  ")
        self.comment_text = scrolledtext.ScrolledText(self, width=20, height=4)
        self.lbl_link = tk.Label(self, text="Web Link: ")
        self.link_web = tk.Entry(self, width=20)
        self.frame = tk.Frame(self)
        self.btn_apply = tk.Button(self.frame, text="Save", width=10, command=self.add)
        self.btn_clear = tk.Button(self.frame, text="Clear", width=10, command= self.clear)

        if self.word:
        
            self.entry_word.insert(0, self.word.word)
            self.entry_definition.insert(tk.INSERT, self.word.definition)
            self.combo_type.set(self.word.type)
            self.comment_text.insert(tk.INSERT, self.word.comment)
            self.link_web.insert(0, self.word.web_link)

    def widgets_layout(self):
   
        self.lbl_word.grid(row=0, column=0, padx=(20, 10), pady=(20, 0), sticky='ew')
        self.entry_word.grid(row=0, column=1, pady=(20, 0), padx=(0,20), sticky='ew')
        self.lbl_definition.grid(row=1, column=0, padx=(20, 10), pady=(10, 0), sticky='ew')
        self.entry_definition.grid(row=1, column=1, pady=(10, 0), padx=(0,20), sticky='ew')
        self.lbl_type.grid(row=3, column=0, padx=(20, 10), pady=(10, 0), sticky='ew')
        self.combo_type.grid(row=3, column=1, pady=(10, 0), padx=(0,20), sticky='ew')
        self.lbl_comment.grid(row=4, column=0, padx=(20, 10), pady=(10, 0), sticky='ew')
        self.comment_text.grid(row=4, column=1, pady=(10, 0), padx=(0,20), sticky='ew')
        self.lbl_link.grid(row=5, column=0, padx=(20, 20), pady=(10, 0), sticky='ew')
        self.link_web.grid(row=5, column=1, pady=(10, 0), padx=(0, 20), sticky='ew')
        self.frame.grid(row=6, column=0, columnspan=2, pady=(10, 20), sticky='e')
        self.btn_clear.grid(row=0, column=0, pady=(10, 20), sticky='ew')
        self.btn_apply.grid(row=0, column=1, pady=(10, 20), padx=(0, 20), sticky='ew')
    
    def configure_grid(self):
   
        self.grid_rowconfigure(4, weight=1)  
        self.grid_columnconfigure(1, weight=1)
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=1)

    def clear(self):
    
        self.entry_word.delete(0, tk.END)
        self.entry_definition.delete("1.0", tk.END)
        self.combo_type.set("")
        self.comment_text.delete("1.0", tk.END)
        self.link_web.delete(0, tk.END)
        
    def add(self):
        
        word = self.entry_word.get()
        definition = self.entry_definition.get("1.0", tk.END).strip()
        type = self.combo_type.get()
        comment = self.comment_text.get("1.0", tk.END).strip()
        link = self.link_web.get()
        self.word = Word(self.word.id if self.word else -1, word, definition, type, comment=comment, web_link=link)
        self.destroy()

class ConfigureWindow(tk.Toplevel):
    
    def __init__(self, parent):
    
        super().__init__(parent)
    
        self.title("Configure Cards")
        self.geometry("350x200")
    
        self.widgets()  
        self.widgets_layout()

    def widgets(self):
    
        self.frame = tk.Frame(self)
        self.lbl_practise = tk.Label(self.frame, text='Type: ')
        self.combo_choices = ttk.Combobox(self.frame, values=self.master.dictionaryItr.types, state='readonly', width=15)
        self.lbl_date_start = tk.Label(self.frame, text='Date (Start): ')
        self.lbl_date_end = tk.Label(self.frame, text='End: ')
        self.entry_date_start = DateEntry(self.frame, width=10)
        self.entry_date_end = DateEntry(self.frame, width=10)
        self.btn_apply = tk.Button(self.frame, text='Apply', command=self.apply_filters)
        if self.master.word_type: 
            self.combo_choices.set(self.master.word_type)
        if self.master.start_date: 
            self.entry_date_start.set_date(self.master.start_date)
        if self.master.end_date: 
            self.entry_date_end.set_date(self.master.end_date)

    def widgets_layout(self):
        
        self.frame.grid(row=0, column=0, columnspan=3, padx=(20, 0), pady=(20,0), sticky='w')
        self.lbl_practise.grid(row=0, column=0, sticky='w')
        self.combo_choices.grid(row=0, column=1, padx=(5,0), sticky='w')
        self.lbl_date_start.grid(row=1, column=0, pady=(5,0), sticky='w')
        self.entry_date_start.grid(row=1, column=1, padx=(5,0), pady=(5,0), sticky='w')
        self.lbl_date_end.grid(row=1, column=2, padx=(5,0), pady=(5,0), sticky='w')
        self.entry_date_end.grid(row=1, column=3, padx=(5,0), pady=(5,0), sticky='w')
        self.btn_apply.grid(row=2, column=1, columnspan=2, pady=(30, 0))

    def apply_filters(self):
        
        self.master.word_type = self.combo_choices.get()
        self.master.start_date = self.entry_date_start.get_date()
        self.master.end_date = self.entry_date_end.get_date()
        self.destroy()

class ViewAllWindow(tk.Toplevel):

    def __init__(self, parent):
        
        super().__init__(parent)
        
        self.title("Database")
        self.geometry("300x400")
        self.typs: list = Dictionary.types 
        self.selected_records = dict()
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        self.widgets()
        self.widgets_layout()
        self.add_records_to_canvas()

    def widgets(self):
        
        self.canvas = tk.Canvas(self, width=280, height=350)
        self.scrollbar = tk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.scrollbar_frame = tk.Frame(self.canvas) 
        self.canvas.create_window((0,0), window=self.scrollbar_frame, anchor='nw', tags="frame")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.btn_frame = tk.Frame(self)
        self.btn_type = ttk.Combobox(self.btn_frame, values=self.typs, state='', width=15, )
        self.btn_delete = tk.Button(self.btn_frame, text="Delete Selected", command=self.delete_selected_records_from_db)
        self.btn_edit = tk.Button(self.btn_frame, text="Edit Selected", command=self.edit_selected_record)
        
        self.canvas.bind("<MouseWheel>", lambda e: self.canvas.yview_scroll(-1 * (e.delta // 120), "units"))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfig("frame", width=e.width))
        self.scrollbar_frame.bind("<Configure>", lambda _: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.btn_type.bind("<<ComboboxSelected>>", self.add_selective_records_to_canvas)

    def widgets_layout(self):
        
        self.canvas.grid(row=0, column=0, sticky='nsew')
        self.scrollbar.grid(row=0, column=1, sticky='ns')
        self.btn_frame.grid(row=1, column=0, columnspan=2, sticky='e', pady=(10,10), padx=(10,2))
        self.btn_type.grid(row=0, column=0)
        self.btn_delete.grid(row=0, column=1)
        self.btn_edit.grid(row=0, column=2)
        self.grid_columnconfigure(0, weight=1)

    def add_records_to_canvas(self):
        for record in self.master.db.get_all_records():
            print(record.word)
            var = tk.IntVar()
            chk = tk.Checkbutton(self.scrollbar_frame, text=record.word, variable=var)
            chk.grid(sticky='w', pady=2, padx=5)
            self.selected_records[record.id] = var

    def add_selective_records_to_canvas(self, _):
        for widget in self.scrollbar_frame.winfo_children():
            widget.destroy()
        self.selected_records.clear()
        selected_word_type = self.btn_type.get()
        for record in self.master.db.get_record_by_type(phrase=selected_word_type):
            var = tk.IntVar()
            chk = tk.Checkbutton(self.scrollbar_frame, text=record.word, variable=var)
            chk.grid(sticky='w', pady=2, padx=5)
            self.selected_records[record.id] = var

    def delete_selected_records_from_db(self):
        for id, var in self.selected_records.items():
            if var.get():
                self.master.db.remove_record_by_id(str(id))
        self.master.update_dic()
        for widget in self.scrollbar_frame.winfo_children():
            widget.destroy()
        self.selected_records.clear()
        self.add_records_to_canvas()
    
    def edit_selected_record(self):
        for id, var in reversed(self.selected_records.items()):
            if var.get():
                record = self.master.db.get_record_by_id(str(id))
                self.master.command_edit(record.word)

class MainWindow(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Flash Cards")
        self.geometry("600x350")
        self.configure(bg="#f0f0f0", background='#bdbdbd')
        self.widgets()
        self.widgets_layout()
        self.widgets_resize()

        self.db = None
        self.word_type = None
        self.start_date = datetime.date(2025, 10, 1)
        self.end_date = datetime.date.today()
        self.dictionaryItr = Dictionary(collection=[])

        self.voice_setup()

    def voice_setup(self):
        engine = pyttsx3.init()
        for voice in engine.getProperty('voices'):
            if "de" in voice.id.lower() or "german" in voice.name.lower():
                self.deuVoiceID = voice.id
            if "en" in voice.id.lower() or "english" in voice.name.lower():
                self.engVoiceID = voice.id

    def update_dic(self, collection=None):
        self.dictionaryItr = Dictionary(collection=self.db.get_all_records() if collection is None else collection)
        # self.btn_next.invoke()

    def widgets(self):
        menubar = tk.Menu(self)
        database_menu = tk.Menu(menubar, tearoff=0)
        database_menu.add_command(label='Create Database', command=self.command_create_db)
        database_menu.add_command(label='Import Database', command=self.command_import_db)
        database_menu.add_command(label='Export Database', command=self.command_export_db)
        menubar.add_cascade(label="Database", menu=database_menu)
        self.config(menu=menubar)

        self.frame = tk.Frame(self, background='#bdbdbd')

        self.subframeWest = tk.Frame(self.frame)
        self.btn_add = tk.Button(self.subframeWest, text="Add", command=self.command_add, width=10)
        self.btn_config = tk.Button(self.subframeWest, text="Configure", command=self.command_configure, width=10)
        self.btn_view = tk.Button(self.subframeWest, text="View All", command=self.command_view_all, width=10)

        self.subframeCenter = tk.Frame(self.frame)
        self.canvas = Canvas(self.subframeCenter, width=300, height=200)

        self.subframeEast = tk.Frame(self.frame)
        self.btn_speaker = tk.Button(self.subframeEast, text="🔊", command=self.command_speaker, font=("Georgia Pro Cond Black", 13), width=4, height=0)
        self.btn_weblink = tk.Button(self.subframeEast, text="🔗", command=self.command_weblink, font=("Georgia Pro Cond Black", 13), width=4, height=0)
        self.btn_edit = tk.Button(self.subframeEast, text="Edit", command=self.command_edit, width=5)

        self.subframeSouth = tk.Frame(self.frame)
        self.btn_prev = tk.Button(self.subframeSouth, text="Prev", command=self.command_prev, width=8)
        self.btn_next = tk.Button(self.subframeSouth, text="Next", command=self.command_next, width=8)
        self.btn_flip = tk.Button(self.subframeSouth, text="Flip", command=self.command_flip, width=17)
    
    def widgets_layout(self):
        self.frame.grid(row=0, rowspan=2, column=0, columnspan=4, padx=20, pady=10)

        self.subframeWest.grid(row=0, column=0, padx=(10, 10))
        self.btn_add.grid(row=0, column=0)
        self.btn_config.grid(row=1, column=0)
        self.btn_view.grid(row=2, column=0)

        self.subframeCenter.grid(row=0, column=1)
        self.canvas.grid(row=0, column=0)

        self.subframeEast.grid(row=0, column=2, padx=(10, 10))
        self.btn_speaker.grid(row=0, column=0, sticky='ws')
        self.btn_weblink.grid(row=1, column=0, sticky='ws')
        self.btn_edit.grid(row=3, column=0, sticky='s') 

        self.subframeSouth.grid(row=1, column=1, pady=(10,0))
        self.btn_prev.grid(row=0, column=0)
        self.btn_next.grid(row=0, column=1)
        self.btn_flip.grid(row=1, column=0, padx=(3,0), columnspan=3) 

    def widgets_resize(self):
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)

    def command_add(self):
        if self.db is None:
            messagebox.showerror("Error", "Connect Database !")
            return

        # todo: pop-up message if the word already exist in db.
        window = AddWindow(self)
        self.wait_window(window)
        if window.word.word and window.word.definition:
            self.db.insert_record(window.word)
            self.dictionaryItr.collection.append(window.word)
            self.dictionaryItr.len_collection += 1

    def command_configure(self):
        if self.db is None:
            messagebox.showerror("Error", "Connect Database !")
            return
            
        window = ConfigureWindow(self)
        self.wait_window(window)
        if not self.word_type:
            if self.start_date == self.end_date:
                collection = self.db.get_record_by_date(self.start_date)
            else:
                collection = self.db.get_record_by_date_range(self.start_date, self.end_date)
        else:
            collection = self.db.get_record_by_filter(self.word_type, self.start_date, self.end_date)
        self.update_dic(collection=collection)

    def command_view_all(self):
        if self.db is None:
            messagebox.showerror("Error", "Connect Database !")
            return
        win = ViewAllWindow(self)
        self.wait_window(win)

    def command_create_db(self):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        db_file = filedialog.asksaveasfilename(
            title="Save Backup As",
            defaultextension=".sql",
            initialfile=f"{timestamp}.sql",
            filetypes=[("SQL files", "*.sql"), ("All files", "*.*")]
        )
        if db_file:
            # if not cancelled
            print("Created DB:", db_file)
            self.db = Database(db_file)
            self.update_dic()

    def command_export_db(self):
        if self.db is None:
            messagebox.showerror("Error", "Connect Database !")
            return
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        db_file = filedialog.asksaveasfilename(
            title="Save Backup As",
            defaultextension=".sql",
            initialfile=f"{timestamp}.sql",
            filetypes=[("SQL files", "*.sql"), ("All files", "*.*")]
        )
        if db_file:
            # if not cancelled
            shutil.copy("database.sql", db_file)
            print("Backup created:", db_file)

    def command_import_db(self):
        file_path = filedialog.askopenfilename(title="Select Database", filetypes=(("Text Files", "*.sql"), ("All Files", "*.*")))
        if file_path:
            # if not cancelled
            self.db = Database(file_path)
            self.update_dic()
            messagebox.showinfo("Success", f"Database Imported with {self.dictionaryItr.len_collection} records !!")

    def command_weblink(self):
        if self.db:
            word = self.db.get_record_by_word(self.canvas.head)
            webbrowser.open(word.web_link)

    def command_speaker(self):
        speaker = pyttsx3.init()
        speaker.setProperty('rate', 120) # words per minute
        speaker.setProperty('volume', 1)
        if self.canvas.is_head:
            speaker.setProperty('voice', self.deuVoiceID)
            speaker.say(self.canvas.head)
        else:
            speaker.setProperty('voice', self.engVoiceID)
            speaker.say(self.canvas.tail)
        speaker.runAndWait()

    def command_edit(self, word: str=None):
        if self.db is None:
            messagebox.showerror("Error", "Connect Database !")
            return
        word = self.db.get_record_by_word(self.canvas.head if not word else word)
        print("Extracted word to edit: ", word.__dict__)
        window = AddWindow(self, word)
        self.wait_window(window)
        if not (window.word.word and window.word.definition): return
        self.db.insert_record(window.word) if window.word.id == -1 else self.db.update_record(window.word)
        self.dictionaryItr.collection[self.dictionaryItr.index] = window.word
        self.canvas.write_text(window.word.word, window.word.comment)

    def command_prev(self):
        if self.dictionaryItr.len_collection:
            record: Word = self.dictionaryItr.previous()
            self.canvas.head = record.word
            self.canvas.comment = record.comment
            self.canvas.tail = record.definition
        else:
            self.canvas.head = "No Cards"
            self.canvas.comment = ''
            self.canvas.tail = "No Cards"
        self.canvas.is_head = True
        self.canvas.write_text(self.canvas.head, self.canvas.comment)

    def command_next(self):
        if self.dictionaryItr.len_collection:
            record: Word = self.dictionaryItr.next()
            self.canvas.head = record.word
            self.canvas.comment = record.comment
            self.canvas.tail = record.definition
        else:
            self.canvas.head = "No Cards"
            self.canvas.comment = ''
            self.canvas.tail = "No Cards"
        self.canvas.is_head = True
        self.canvas.write_text(self.canvas.head, self.canvas.comment)
        
    def command_flip(self):
        if self.canvas.is_head:
            self.canvas.write_text(self.canvas.tail)
            self.canvas.is_head = False
        else:
            self.canvas.is_head = True
            self.canvas.write_text(self.canvas.head, self.canvas.comment)
    

if __name__ == '__main__':
    app = MainWindow()
    app.mainloop()