"""
Smart Electricity Management System
Python 3 + Tkinter desktop GUI
Features: Ohm's Law, Power, Energy, Bill, Appliance Comparison,
session calculation history, and warning above 100 kWh units.
Run: python smart_electricity_manager.py
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

BG = "#F3F6FA"
NAVY = "#142B45"
BLUE = "#2563EB"
PALE = "#E8F0FE"
TEXT = "#172B4D"
MUTED = "#64748B"
GREEN = "#15803D"
RED = "#B91C1C"
WHITE = "#FFFFFF"


class ElectricityManager(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Smart Electricity Management System")
        self.geometry("1120x740")
        self.minsize(960, 650)
        self.configure(bg=BG)
        self.history = []
        self._configure_style()
        self._build_shell()
        self.show_page("Dashboard")

    def _configure_style(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TFrame", background=BG)
        style.configure("TLabel", background=BG, foreground=TEXT, font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 23, "bold"), foreground=NAVY)
        style.configure("Sub.TLabel", font=("Segoe UI", 10), foreground=MUTED)
        style.configure("Card.TFrame", background=WHITE, relief="flat")
        style.configure("TEntry", padding=8, font=("Segoe UI", 11))
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=(12, 9))
        style.configure("Primary.TButton", background=BLUE, foreground=WHITE)
        style.map("Primary.TButton", background=[("active", "#1D4ED8")])
        style.configure("Nav.TButton", background=NAVY, foreground="#DCE7F5",
                        anchor="w", padding=(16, 12), font=("Segoe UI", 10))
        style.map("Nav.TButton", background=[("active", "#234365")],
                  foreground=[("active", WHITE)])
        style.configure("Treeview", rowheight=30, font=("Segoe UI", 9))
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))

    def _build_shell(self):
        header = tk.Frame(self, bg=NAVY, height=76)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="⚡", bg=NAVY, fg="#FACC15",
                 font=("Segoe UI", 27, "bold")).pack(side="left", padx=(22, 10))
        title_box = tk.Frame(header, bg=NAVY)
        title_box.pack(side="left", pady=13)
        tk.Label(title_box, text="SMART ELECTRICITY",
                 bg=NAVY, fg=WHITE, font=("Segoe UI", 15, "bold")).pack(anchor="w")
        tk.Label(title_box, text="MANAGEMENT SYSTEM",
                 bg=NAVY, fg="#B8C8DA", font=("Segoe UI", 9)).pack(anchor="w")
        tk.Label(header, text="PYTHON DESKTOP APPLICATION",
                 bg=NAVY, fg="#B8C8DA", font=("Segoe UI", 9, "bold")).pack(
                     side="right", padx=24)

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True)
        self.sidebar = tk.Frame(body, bg=NAVY, width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)
        tk.Label(self.sidebar, text="MAIN MENU", bg=NAVY, fg="#8FA8C2",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=18, pady=(22, 10))
        self.nav_items = [
            ("Dashboard", "▦  Dashboard"),
            ("Ohm's Law", "∿  Ohm's Law"),
            ("Power Calculator", "ϟ  Power Calculator"),
            ("Energy Calculator", "◷  Energy Consumption"),
            ("Bill Calculator", "₨  Electricity Bill"),
            ("Appliance Comparison", "⇄  Appliance Comparison"),
            ("Calculation History", "▤  Calculation History"),
        ]
        for page, label in self.nav_items:
            ttk.Button(self.sidebar, text=label, style="Nav.TButton",
                       command=lambda p=page: self.show_page(p)).pack(fill="x", padx=9, pady=3)
        ttk.Button(self.sidebar, text="⏻  Exit Application", style="Nav.TButton",
                   command=self._exit).pack(side="bottom", fill="x", padx=9, pady=16)

        self.content = tk.Frame(body, bg=BG)
        self.content.pack(side="left", fill="both", expand=True, padx=28, pady=24)
        self.current_page = None

    def _exit(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit the application?"):
            self.destroy()

    def show_page(self, page):
        self.current_page = page
        for widget in self.content.winfo_children():
            widget.destroy()
        if page == "Dashboard":
            self._dashboard()
        elif page == "Ohm's Law":
            self._ohms_page()
        elif page == "Power Calculator":
            self._power_page()
        elif page == "Energy Calculator":
            self._energy_page()
        elif page == "Bill Calculator":
            self._bill_page()
        elif page == "Appliance Comparison":
            self._compare_page()
        elif page == "Calculation History":
            self._history_page()

    def _heading(self, title, subtitle):
        ttk.Label(self.content, text=title, style="Title.TLabel").pack(anchor="w")
        ttk.Label(self.content, text=subtitle, style="Sub.TLabel").pack(anchor="w", pady=(4, 20))

    def _card(self, parent=None):
        return tk.Frame(parent or self.content, bg=WHITE, highlightbackground="#E1E8F0",
                        highlightthickness=1, bd=0)

    def _field(self, parent, label, default=""):
        wrap = tk.Frame(parent, bg=WHITE)
        wrap.pack(fill="x", pady=7)
        tk.Label(wrap, text=label, bg=WHITE, fg=TEXT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 5))
        entry = ttk.Entry(wrap)
        entry.pack(fill="x")
        if default:
            entry.insert(0, default)
        return entry

    def _result_box(self, parent):
        box = tk.Frame(parent, bg=PALE, padx=14, pady=12)
        box.pack(fill="x", pady=(14, 0))
        label = tk.Label(box, text="Your result will appear here.",
                         bg=PALE, fg=NAVY, font=("Segoe UI", 11, "bold"),
                         justify="left", wraplength=650)
        label.pack(anchor="w")
        return label

    def _number(self, entry, label):
        raw = entry.get().strip()
        if not raw:
            raise ValueError(f"Please enter {label}.")
        value = float(raw)
        if value < 0:
            raise ValueError(f"{label} cannot be negative.")
        return value

    def _record(self, operation, result):
        self.history.insert(0, {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operation": operation,
            "result": result
        })

    def _show_error(self, error):
        messagebox.showerror("Input Error", str(error))

    def _dashboard(self):
        self._heading("Dashboard", "Welcome to your electricity calculation and consumption workspace.")
        stats = tk.Frame(self.content, bg=BG)
        stats.pack(fill="x")
        cards = [
            ("CALCULATORS", "5", "Electrical and energy tools"),
            ("HISTORY RECORDS", str(len(self.history)), "This session's calculations"),
            ("CONSUMPTION LIMIT", "100 units", "Warning threshold from proposal"),
        ]
        for title, value, desc in cards:
            card = self._card(stats)
            card.pack(side="left", fill="both", expand=True, padx=(0, 12), ipady=13)
            tk.Label(card, text=title, bg=WHITE, fg=MUTED,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=16, pady=(12, 5))
            tk.Label(card, text=value, bg=WHITE, fg=NAVY,
                     font=("Segoe UI", 22, "bold")).pack(anchor="w", padx=16)
            tk.Label(card, text=desc, bg=WHITE, fg=MUTED,
                     font=("Segoe UI", 9)).pack(anchor="w", padx=16, pady=(3, 12))

        intro = self._card()
        intro.pack(fill="x", pady=18, ipady=10)
        tk.Label(intro, text="QUICK ACCESS", bg=WHITE, fg=NAVY,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=18, pady=(16, 8))
        grid = tk.Frame(intro, bg=WHITE)
        grid.pack(fill="x", padx=12, pady=(0, 14))
        for i, (page, label) in enumerate([
            ("Ohm's Law", "Ohm's Law Calculator"),
            ("Power Calculator", "Electrical Power"),
            ("Energy Calculator", "Energy Consumption"),
            ("Bill Calculator", "Electricity Bill"),
            ("Appliance Comparison", "Compare Appliances"),
            ("Calculation History", "View History"),
        ]):
            ttk.Button(grid, text=label, style="Primary.TButton",
                       command=lambda p=page: self.show_page(p)).grid(
                           row=i // 3, column=i % 3, sticky="ew", padx=6, pady=6)
        for c in range(3):
            grid.columnconfigure(c, weight=1)

        note = tk.Frame(self.content, bg="#FFF7E6", padx=15, pady=12)
        note.pack(fill="x")
        tk.Label(note, text="IMPORTANT", bg="#FFF7E6", fg="#92400E",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Label(note, text="The system displays a warning whenever calculated energy consumption exceeds 100 kWh units.",
                 bg="#FFF7E6", fg="#92400E", wraplength=700, justify="left").pack(anchor="w", pady=(4, 0))

    def _standard_page(self, title, subtitle, fields, button_text, callback):
        self._heading(title, subtitle)
        card = self._card()
        card.pack(fill="x", anchor="n", padx=2)
        inner = tk.Frame(card, bg=WHITE)
        inner.pack(fill="x", padx=22, pady=18)
        entries = {}
        for key, label, default in fields:
            entries[key] = self._field(inner, label, default)
        result = self._result_box(inner)
        ttk.Button(inner, text=button_text, style="Primary.TButton",
                   command=lambda: callback(entries, result)).pack(anchor="w", pady=(14, 0))
        return entries, result

    def _ohms_page(self):
        def calculate(e, result):
            try:
                mode = choice.get()
                if mode == "Voltage (V = I × R)":
                    i, r = self._number(e["i"], "current"), self._number(e["r"], "resistance")
                    answer, unit = i * r, "V"
                elif mode == "Current (I = V ÷ R)":
                    v, r = self._number(e["v"], "voltage"), self._number(e["r"], "resistance")
                    if r == 0: raise ValueError("Resistance must be greater than zero.")
                    answer, unit = v / r, "A"
                else:
                    v, i = self._number(e["v"], "voltage"), self._number(e["i"], "current")
                    if i == 0: raise ValueError("Current must be greater than zero.")
                    answer, unit = v / i, "Ω"
                msg = f"{mode.split(' ')[0]} = {answer:.4g} {unit}"
                result.config(text=msg)
                self._record("Ohm's Law", msg)
            except Exception as ex: self._show_error(ex)

        self._heading("Ohm's Law Calculator", "Calculate voltage, current, or resistance using V = I × R.")
        card = self._card(); card.pack(fill="x")
        inner = tk.Frame(card, bg=WHITE); inner.pack(fill="x", padx=22, pady=18)
        tk.Label(inner, text="Select the value to calculate", bg=WHITE, fg=TEXT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")
        choice = tk.StringVar(value="Voltage (V = I × R)")
        ttk.Combobox(inner, textvariable=choice, state="readonly",
                     values=["Voltage (V = I × R)", "Current (I = V ÷ R)",
                             "Resistance (R = V ÷ I)"]).pack(fill="x", pady=(5, 12))
        entries = {}
        for key, label in [("v", "Voltage (V)"), ("i", "Current (A)"), ("r", "Resistance (Ω)")]:
            entries[key] = self._field(inner, label)
        result = self._result_box(inner)
        ttk.Button(inner, text="Calculate", style="Primary.TButton",
                   command=lambda: calculate(entries, result)).pack(anchor="w", pady=(14, 0))

    def _power_page(self):
        def calc(e, r):
            try:
                p = self._number(e["v"], "voltage") * self._number(e["i"], "current")
                msg = f"Electrical Power = {p:.4g} W"
                r.config(text=msg); self._record("Electrical Power", msg)
            except Exception as ex: self._show_error(ex)
        self._standard_page("Electrical Power Calculator", "Calculate electrical power using P = V × I.",
                            [("v", "Voltage (V)", ""), ("i", "Current (A)", "")],
                            "Calculate Power", calc)

    def _energy_page(self):
        def calc(e, r):
            try:
                power = self._number(e["p"], "appliance power")
                hours = self._number(e["h"], "usage time")
                units = power * hours / 1000
                msg = f"Energy Consumption = {units:.4g} kWh (units)"
                r.config(text=msg); self._record("Energy Consumption", msg)
                if units > 100:
                    messagebox.showwarning("High Consumption Warning",
                        f"Consumption is {units:.4g} units, which exceeds the 100-unit limit.")
            except Exception as ex: self._show_error(ex)
        self._standard_page("Energy Consumption Calculator",
                            "Calculate energy in kWh: (Power in watts × Time in hours) ÷ 1000.",
                            [("p", "Appliance Power (W)", ""), ("h", "Usage Time (hours)", "")],
                            "Calculate Energy", calc)

    def _bill_page(self):
        def calc(e, r):
            try:
                units = self._number(e["u"], "consumed units")
                rate = self._number(e["rate"], "rate per unit")
                bill = units * rate
                msg = f"Estimated Electricity Bill = {bill:,.2f}"
                r.config(text=msg); self._record("Electricity Bill", msg)
                if units > 100:
                    messagebox.showwarning("High Consumption Warning",
                        f"Consumption is {units:.4g} units, which exceeds the 100-unit limit.")
            except Exception as ex: self._show_error(ex)
        self._standard_page("Electricity Bill Calculator",
                            "Estimate the bill using Total Bill = Units Consumed × Rate Per Unit.",
                            [("u", "Units Consumed (kWh)", ""), ("rate", "Rate Per Unit", "")],
                            "Calculate Bill", calc)

    def _compare_page(self):
        def calc(e, r):
            try:
                a = self._number(e["p1"], "Appliance 1 power") * self._number(e["h1"], "Appliance 1 hours") / 1000
                b = self._number(e["p2"], "Appliance 2 power") * self._number(e["h2"], "Appliance 2 hours") / 1000
                if a > b: verdict = "Appliance 1 consumes more electricity."
                elif b > a: verdict = "Appliance 2 consumes more electricity."
                else: verdict = "Both appliances consume the same amount of electricity."
                msg = f"Appliance 1: {a:.4g} kWh\\nAppliance 2: {b:.4g} kWh\\n{verdict}"
                r.config(text=msg); self._record("Appliance Comparison", msg.replace("\\n", " | "))
            except Exception as ex: self._show_error(ex)

        self._heading("Appliance Usage Comparison", "Compare two appliances using their power ratings and usage time.")
        card = self._card(); card.pack(fill="x")
        inner = tk.Frame(card, bg=WHITE); inner.pack(fill="x", padx=22, pady=18)
        entries = {}
        for idx, name in [(1, "Appliance 1"), (2, "Appliance 2")]:
            section = tk.Frame(inner, bg=WHITE)
            section.pack(fill="x", pady=4)
            tk.Label(section, text=name, bg=WHITE, fg=NAVY,
                     font=("Segoe UI", 11, "bold")).pack(anchor="w")
            row = tk.Frame(section, bg=WHITE); row.pack(fill="x")
            for key, label in [(f"p{idx}", "Power (W)"), (f"h{idx}", "Usage (hours)")]:
                wrap = tk.Frame(row, bg=WHITE); wrap.pack(side="left", fill="x", expand=True, padx=(0, 12))
                tk.Label(wrap, text=label, bg=WHITE, fg=TEXT).pack(anchor="w", pady=(5, 3))
                ent = ttk.Entry(wrap); ent.pack(fill="x"); entries[key] = ent
        result = self._result_box(inner)
        ttk.Button(inner, text="Compare Appliances", style="Primary.TButton",
                   command=lambda: calc(entries, result)).pack(anchor="w", pady=(14, 0))

    def _history_page(self):
        self._heading("Calculation History", "Previous calculations from the current application session.")
        card = self._card(); card.pack(fill="both", expand=True)
        top = tk.Frame(card, bg=WHITE); top.pack(fill="x", padx=16, pady=14)
        tk.Label(top, text=f"TOTAL RECORDS: {len(self.history)}", bg=WHITE,
                 fg=MUTED, font=("Segoe UI", 9, "bold")).pack(side="left")
        ttk.Button(top, text="Clear History", command=self._clear_history).pack(side="right")
        columns = ("time", "operation", "result")
        tree = ttk.Treeview(card, columns=columns, show="headings")
        tree.heading("time", text="DATE & TIME")
        tree.heading("operation", text="CALCULATION")
        tree.heading("result", text="RESULT")
        tree.column("time", width=165, anchor="w")
        tree.column("operation", width=190, anchor="w")
        tree.column("result", width=520, anchor="w")
        tree.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        for item in self.history:
            tree.insert("", "end", values=(item["time"], item["operation"], item["result"]))
        if not self.history:
            tk.Label(card, text="No calculations yet. Use a calculator to create your first history record.",
                     bg=WHITE, fg=MUTED, font=("Segoe UI", 10)).pack(pady=10)

    def _clear_history(self):
        if messagebox.askyesno("Clear History", "Delete all calculation records from this session?"):
            self.history.clear()
            self._history_page()


if __name__ == "__main__":
    app = ElectricityManager()
    app.mainloop()
# Updated for CE-103 Lab 13
