import tkinter as tk
from tkinter import ttk, messagebox
import csv
from pathlib import Path
from datetime import datetime

DATA_FILE = Path(__file__).with_name("expenses.csv")

CATEGORIES = ["Food", "Transport", "Education", "Shopping", "Bills", "Health", "Other"]

class ExpenseTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PocketWise - Personal Expense Tracker")
        self.root.geometry("980x650")
        self.root.minsize(850, 560)
        self.root.configure(bg="#F7F4EC")

        self.expenses = []
        self.current_filter = "All"

        self.setup_styles()
        self.build_ui()
        self.load_expenses()
        self.refresh_table()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#FFFDF8",
            fieldbackground="#FFFDF8",
            foreground="#2C3A35",
            rowheight=30,
            borderwidth=0,
            font=("Segoe UI", 10)
        )
        style.configure(
            "Treeview.Heading",
            background="#2E7D67",
            foreground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat"
        )
        style.map("Treeview.Heading", background=[("active", "#276A58")])

        style.configure(
            "TCombobox",
            fieldbackground="white",
            background="white",
            padding=7
        )

    def build_ui(self):
        header = tk.Frame(self.root, bg="#2E7D67", height=90)
        header.pack(fill="x")

        title_wrap = tk.Frame(header, bg="#2E7D67")
        title_wrap.pack(side="left", padx=28, pady=18)

        tk.Label(
            title_wrap,
            text="PocketWise",
            font=("Segoe UI", 24, "bold"),
            bg="#2E7D67",
            fg="white"
        ).pack(anchor="w")

        tk.Label(
            title_wrap,
            text="Personal Expense Tracker",
            font=("Segoe UI", 10),
            bg="#2E7D67",
            fg="#D9EFE8"
        ).pack(anchor="w")

        self.summary_label = tk.Label(
            header,
            text="Total Spent: Rs. 0.00",
            font=("Segoe UI", 14, "bold"),
            bg="#2E7D67",
            fg="#FFF2B2"
        )
        self.summary_label.pack(side="right", padx=28)

        body = tk.Frame(self.root, bg="#F7F4EC")
        body.pack(fill="both", expand=True, padx=22, pady=20)

        left = tk.Frame(body, bg="#FFFDF8", bd=0, highlightthickness=1, highlightbackground="#E7DFCF")
        left.pack(side="left", fill="y", padx=(0, 16))

        right = tk.Frame(body, bg="#FFFDF8", bd=0, highlightthickness=1, highlightbackground="#E7DFCF")
        right.pack(side="left", fill="both", expand=True)

        self.build_form(left)
        self.build_table(right)

    def build_form(self, parent):
        tk.Label(
            parent,
            text="Add Expense",
            font=("Segoe UI", 16, "bold"),
            bg="#FFFDF8",
            fg="#263832"
        ).pack(anchor="w", padx=20, pady=(20, 4))

        tk.Label(
            parent,
            text="Enter your daily spending details.",
            font=("Segoe UI", 9),
            bg="#FFFDF8",
            fg="#7B867F"
        ).pack(anchor="w", padx=20, pady=(0, 18))

        form = tk.Frame(parent, bg="#FFFDF8")
        form.pack(fill="x", padx=20)

        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        self.description_var = tk.StringVar()
        self.amount_var = tk.StringVar()
        self.category_var = tk.StringVar(value=CATEGORIES[0])

        self.make_field(form, "Date (YYYY-MM-DD)", self.date_var)
        self.make_field(form, "Description", self.description_var)
        self.make_field(form, "Amount (Rs.)", self.amount_var)

        tk.Label(
            form,
            text="Category",
            font=("Segoe UI", 9, "bold"),
            bg="#FFFDF8",
            fg="#40534C"
        ).pack(anchor="w", pady=(10, 5))

        category_box = ttk.Combobox(
            form,
            textvariable=self.category_var,
            values=CATEGORIES,
            state="readonly"
        )
        category_box.pack(fill="x")

        tk.Button(
            form,
            text="Add Expense",
            command=self.add_expense,
            bg="#F4A261",
            fg="white",
            activebackground="#DF8B49",
            activeforeground="white",
            bd=0,
            padx=12,
            pady=11,
            font=("Segoe UI", 10, "bold"),
            cursor="hand2"
        ).pack(fill="x", pady=(22, 10))

        tk.Button(
            form,
            text="Clear Fields",
            command=self.clear_fields,
            bg="#E8E2D6",
            fg="#48564F",
            activebackground="#D8D0C3",
            bd=0,
            padx=12,
            pady=9,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        ).pack(fill="x")

        tip = tk.Label(
            parent,
            text="Tip: Your expenses are saved automatically\nin expenses.csv.",
            font=("Segoe UI", 9),
            bg="#FFF7E8",
            fg="#7C6646",
            justify="left",
            padx=12,
            pady=10
        )
        tip.pack(fill="x", padx=20, pady=22)

    def make_field(self, parent, label_text, variable):
        tk.Label(
            parent,
            text=label_text,
            font=("Segoe UI", 9, "bold"),
            bg="#FFFDF8",
            fg="#40534C"
        ).pack(anchor="w", pady=(10, 5))

        entry = tk.Entry(
            parent,
            textvariable=variable,
            font=("Segoe UI", 10),
            bg="white",
            fg="#263832",
            insertbackground="#263832",
            relief="solid",
            bd=1
        )
        entry.pack(fill="x", ipady=7)

    def build_table(self, parent):
        top = tk.Frame(parent, bg="#FFFDF8")
        top.pack(fill="x", padx=18, pady=(18, 10))

        tk.Label(
            top,
            text="Expense History",
            font=("Segoe UI", 16, "bold"),
            bg="#FFFDF8",
            fg="#263832"
        ).pack(side="left")

        self.filter_var = tk.StringVar(value="All")
        filter_box = ttk.Combobox(
            top,
            textvariable=self.filter_var,
            values=["All"] + CATEGORIES,
            state="readonly",
            width=16
        )
        filter_box.pack(side="right")
        filter_box.bind("<<ComboboxSelected>>", lambda event: self.apply_filter())

        tk.Label(
            top,
            text="Filter:",
            font=("Segoe UI", 9, "bold"),
            bg="#FFFDF8",
            fg="#63706B"
        ).pack(side="right", padx=(0, 8))

        table_wrap = tk.Frame(parent, bg="#FFFDF8")
        table_wrap.pack(fill="both", expand=True, padx=18, pady=(0, 10))

        columns = ("date", "description", "category", "amount")
        self.tree = ttk.Treeview(table_wrap, columns=columns, show="headings")

        self.tree.heading("date", text="Date")
        self.tree.heading("description", text="Description")
        self.tree.heading("category", text="Category")
        self.tree.heading("amount", text="Amount (Rs.)")

        self.tree.column("date", width=110, anchor="center")
        self.tree.column("description", width=250)
        self.tree.column("category", width=120, anchor="center")
        self.tree.column("amount", width=120, anchor="e")

        scrollbar = ttk.Scrollbar(table_wrap, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        action_bar = tk.Frame(parent, bg="#FFFDF8")
        action_bar.pack(fill="x", padx=18, pady=(0, 18))

        tk.Button(
            action_bar,
            text="Delete Selected",
            command=self.delete_selected,
            bg="#D95D5D",
            fg="white",
            activebackground="#BD4B4B",
            activeforeground="white",
            bd=0,
            padx=14,
            pady=9,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        ).pack(side="left")

        tk.Button(
            action_bar,
            text="Show All",
            command=self.show_all,
            bg="#E3EFEA",
            fg="#2E7D67",
            activebackground="#D0E4DC",
            bd=0,
            padx=14,
            pady=9,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        ).pack(side="left", padx=10)

        self.count_label = tk.Label(
            action_bar,
            text="0 records",
            font=("Segoe UI", 9),
            bg="#FFFDF8",
            fg="#7B867F"
        )
        self.count_label.pack(side="right")

    def add_expense(self):
        date = self.date_var.get().strip()
        description = self.description_var.get().strip()
        amount_text = self.amount_var.get().strip()
        category = self.category_var.get().strip()

        if not date or not description or not amount_text:
            messagebox.showwarning("Missing Details", "Please fill in all required fields.")
            return

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Invalid Date", "Use date format YYYY-MM-DD.")
            return

        try:
            amount = float(amount_text)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Amount", "Enter a valid amount greater than 0.")
            return

        expense = {
            "date": date,
            "description": description,
            "category": category,
            "amount": amount
        }

        self.expenses.append(expense)
        self.save_expenses()
        self.clear_fields()
        self.refresh_table()

        messagebox.showinfo("Saved", "Expense added successfully.")

    def clear_fields(self):
        self.date_var.set(datetime.now().strftime("%Y-%m-%d"))
        self.description_var.set("")
        self.amount_var.set("")
        self.category_var.set(CATEGORIES[0])

    def load_expenses(self):
        if not DATA_FILE.exists():
            return

        try:
            with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    self.expenses.append({
                        "date": row["date"],
                        "description": row["description"],
                        "category": row["category"],
                        "amount": float(row["amount"])
                    })
        except Exception as error:
            messagebox.showerror("Load Error", f"Could not load saved data.\n{error}")

    def save_expenses(self):
        try:
            with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=["date", "description", "category", "amount"]
                )
                writer.writeheader()
                writer.writerows(self.expenses)
        except Exception as error:
            messagebox.showerror("Save Error", f"Could not save data.\n{error}")

    def apply_filter(self):
        self.current_filter = self.filter_var.get()
        self.refresh_table()

    def show_all(self):
        self.current_filter = "All"
        self.filter_var.set("All")
        self.refresh_table()

    def get_visible_expenses(self):
        if self.current_filter == "All":
            return list(enumerate(self.expenses))

        return [
            (index, expense)
            for index, expense in enumerate(self.expenses)
            if expense["category"] == self.current_filter
        ]

    def refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        visible = self.get_visible_expenses()

        for original_index, expense in visible:
            self.tree.insert(
                "",
                "end",
                iid=str(original_index),
                values=(
                    expense["date"],
                    expense["description"],
                    expense["category"],
                    f'{expense["amount"]:,.2f}'
                )
            )

        total = sum(expense["amount"] for expense in self.expenses)
        self.summary_label.config(text=f"Total Spent: Rs. {total:,.2f}")
        self.count_label.config(text=f"{len(visible)} records")

    def delete_selected(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("No Selection", "Select an expense to delete.")
            return

        if not messagebox.askyesno("Confirm Delete", "Delete the selected expense?"):
            return

        indexes = sorted([int(item_id) for item_id in selected], reverse=True)

        for index in indexes:
            if 0 <= index < len(self.expenses):
                self.expenses.pop(index)

        self.save_expenses()
        self.refresh_table()


if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()
