# Import required libraries
import sqlite3
import tkinter as tk
from tkinter import ttk

# Define Pregnancy class
class Pregnancy:

    def __init__(self, id, name, address, telephone_number, age, due_date):
        self.id = id
        self.name = name
        self.address = address
        self.telephone_number = telephone_number
        self.age = age
        self.due_date = due_date

    def __str__(self):
        return f"ID: {self.id}, Name: {self.name}, Address: {self.address}, Telephone Number: {self.telephone_number}, Age: {self.age}, Due Date: {self.due_date}"

    def __repr__(self):
        return str(self)

# Define the DAO class
class PregnancyDao:

    # Constructor and destructor
    def __init__(self):
        self.connection = sqlite3.connect("pregnancies.db")
        self.cursor = self.connection.cursor()
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS pregnancy (
            id INTEGER PRIMARY KEY,
            name TEXT,
            address TEXT,
            telephone_number TEXT,
            age INTEGER,
            due_date TEXT
            )""")

    def __del__(self):
        self.connection.close()

    # CRUD operations

    # CREATE
    def addPregnancy(self, pregnancy):
        sql = ("INSERT INTO pregnancy VALUES(NULL, ?, ?, ?, ?, ?)")
        args = (pregnancy.name, pregnancy.address, pregnancy.telephone_number, pregnancy.age, pregnancy.due_date)
        self.cursor.execute(sql, args)
        self.connection.commit()

    # READ
    def getPregnancy(self, id):
        sql = ("SELECT * FROM pregnancy WHERE id = ?")
        args = (str(id),)
        row = self.cursor.execute(sql, args).fetchall()[0]
        return Pregnancy(row[0], row[1], row[2], row[3], row[4], row[5])

    def getAllPregnancies(self):
        pregnancies = []
        rows = self.cursor.execute("SELECT * FROM pregnancy").fetchall()
        for row in rows:
            pregnancies.append(Pregnancy(row[0], row[1], row[2], row[3], row[4], row[5]))
        return pregnancies

    # UPDATE
    def updatePregnancy(self, pregnancy):
        sql = ("""UPDATE pregnancy
            SET name = ?, address = ?, telephone_number = ?, age = ?, due_date = ?
            WHERE id = ?""")
        args = (pregnancy.name, pregnancy.address, pregnancy.telephone_number, pregnancy.age, pregnancy.due_date, pregnancy.id)
        self.cursor.execute(sql, args)
        self.connection.commit()

    # DELETE
    def deletePregnancy(self, id):
        sql = ("DELETE FROM pregnancy WHERE id = ?")
        args = (str(id),)
        self.cursor.execute(sql, args)
        self.connection.commit()

# Define Tkinter application
class PregnancyClinic(tk.Tk):

    # Constructor
    def __init__(self):
        super().__init__()
        self.title("Pregnancy Clinic App")
        self.geometry("960x400")
        self.myPregnancyDao = PregnancyDao() # this allows us to store and retrieve Pregnancy objects
        self.buildWidgets() # Utility method to do all the GUI building work
        self.allPregnancies = self.myPregnancyDao.getAllPregnancies()
        for pregnancy in self.allPregnancies:
            self.listbox.insert(tk.END, str(pregnancy))

    #Destructor
    def __del__(self):
        del self.myPregnancyDao

    # Widgets
    def buildWidgets(self):
        # Entry fields
        self.name_label = ttk.Label(self, text="Name:")
        self.name_label.grid(row=0, column=0, sticky="w", padx=10, pady=5)
        self.name_entry = ttk.Entry(self)
        self.name_entry.grid(row=0, column=1, padx=10, pady=5)

        self.address_label = ttk.Label(self, text="Address:")
        self.address_label.grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.address_entry = ttk.Entry(self)
        self.address_entry.grid(row=1, column=1, padx=10, pady=5)

        self.telephone_label = ttk.Label(self, text="Telephone Number:")
        self.telephone_label.grid(row=0, column=2, sticky="w", padx=10, pady=5)
        self.telephone_entry = ttk.Entry(self)
        self.telephone_entry.grid(row=0, column=3, padx=10, pady=5)

        self.age_label = ttk.Label(self, text="Age:")
        self.age_label.grid(row=1, column=2, sticky="w", padx=10, pady=5)
        self.age_entry = ttk.Entry(self)
        self.age_entry.grid(row=1, column=3, padx=10, pady=5)

        self.due_date_label = ttk.Label(self, text="Due Date:")
        self.due_date_label.grid(row=0, column=4, sticky="w", padx=10, pady=5)
        self.due_date_entry = ttk.Entry(self)
        self.due_date_entry.grid(row=0, column=5, padx=10, pady=5)

        # Action buttons
        self.add_button = ttk.Button(self, text="Add", command=self.add_item)
        self.add_button.grid(row=2, column=0, pady=10)
        self.update_button = ttk.Button(self, text="Update", command=self.update_item)
        self.update_button.grid(row=2, column=1, pady=10)
        self.delete_button = ttk.Button(self, text="Delete", command=self.delete_item)
        self.delete_button.grid(row=2, column=2, pady=10)

        # Listbox
        self.listbox = tk.Listbox(self, height=15, width=100)
        self.listbox.grid(row=3, column=0, columnspan=6, padx=10, pady=5)
        self.listbox.bind('<<ListboxSelect>>', self.on_listbox_select)

    # Actions
    def add_item(self):
        pregnancy = Pregnancy(0, self.name_entry.get(), self.address_entry.get(), self.telephone_entry.get(), self.age_entry.get(), self.due_date_entry.get())
        self.myPregnancyDao.addPregnancy(pregnancy)
        self.clearEntryFields()
        self.reloadListBox()

    def update_item(self):
        index = self.listbox.curselection()
        if index:
            pregnancy = self.allPregnancies[index[0]]

            pregnancy.name = self.name_entry.get()
            pregnancy.address = self.address_entry.get()
            pregnancy.telephone_number = self.telephone_entry.get()
            pregnancy.age = self.age_entry.get()
            pregnancy.due_date = self.due_date_entry.get()

            self.myPregnancyDao.updatePregnancy(pregnancy)
            self.clearEntryFields()
            self.reloadListBox()

    def delete_item(self):
        index = self.listbox.curselection()
        if index:
            pregnancy = self.allPregnancies[index[0]]
            self.myPregnancyDao.deletePregnancy(pregnancy.id)
            self.clearEntryFields()
            self.reloadListBox()

    def on_listbox_select(self, event):
        index = self.listbox.curselection()
        if index:
            self.clearEntryFields()  # Clearing all the entry fields before inserting new data
            pregnancy = self.allPregnancies[index[0]]
            self.name_entry.insert(0, pregnancy.name)
            self.address_entry.insert(0, pregnancy.address)
            self.telephone_entry.insert(0, pregnancy.telephone_number)
            self.age_entry.insert(0, pregnancy.age)
            self.due_date_entry.insert(0, pregnancy.due_date)

    # Utility methods
    def clearEntryFields(self):
        self.name_entry.delete(0, tk.END)
        self.address_entry.delete(0, tk.END)
        self.telephone_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.due_date_entry.delete(0, tk.END)

    def reloadListBox(self):
        self.listbox.delete(0, tk.END)
        self.allPregnancies = self.myPregnancyDao.getAllPregnancies()
        for pregnancy in self.allPregnancies:
            self.listbox.insert(tk.END, str(pregnancy))

# Define main program
if __name__ == "__main__":
    app = PregnancyClinic()
    app.mainloop()
    del app