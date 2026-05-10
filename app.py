import tkinter as tk
from tkinter import messagebox
import subprocess

# GLOBAL SALT SUPPLY CHAIN DASHBOARD

# Main window
root = tk.Tk()

root.title(
    "Global Salt Supply Chain Intelligence System"
)

root.geometry("900x600")

root.configure(bg="#f4f4f4")

# TITLE

title = tk.Label(
    root,
    text="Global Salt Supply Chain Intelligence System",
    font=("Arial", 24, "bold"),
    bg="#f4f4f4",
    fg="#1f4e79"
)

title.pack(pady=20)

# Subtitle
subtitle = tk.Label(
    root,
    text="Knowledge Graph • B2B Distribution • Risk Intelligence",
    font=("Arial", 14),
    bg="#f4f4f4",
    fg="#555555"
)

subtitle.pack(pady=5)

# DESCRIPTION

description = tk.Label(
    root,
    text="""
Build a knowledge graph mapping the distribution network of salt
from origin to global B2B supply chain breakdown analysis.
""",
    font=("Arial", 12),
    bg="#f4f4f4",
    fg="#333333",
    justify="center"
)

description.pack(pady=15)
# STATUS LABEL

status_label = tk.Label(
    root,
    text="System Ready",
    font=("Arial", 12, "bold"),
    bg="#f4f4f4",
    fg="green"
)

status_label.pack(pady=10)

# FUNCTIONS

# Run Data Cleaning
def run_cleaning():

    try:

        status_label.config(
            text="Running Data Cleaning...",
            fg="blue"
        )

        subprocess.run(
            ["python", "scripts/clean_data.py"],
            check=True
        )

        status_label.config(
            text="Data Cleaning Completed Successfully",
            fg="green"
        )

        messagebox.showinfo(
            "Success",
            "Data Cleaning Completed Successfully"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

# Generate Knowledge Graph
def generate_graph():

    try:

        status_label.config(
            text="Generating Knowledge Graph...",
            fg="blue"
        )

        subprocess.run(
            ["python", "scripts/create_knowledge_graph.py"],
            check=True
        )

        status_label.config(
            text="Knowledge Graph Generated Successfully",
            fg="green"
        )

        messagebox.showinfo(
            "Success",
            "Knowledge Graph Generated Successfully"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

# Run Risk Analysis
def run_risk_analysis():

    try:

        status_label.config(
            text="Running Risk Analysis...",
            fg="blue"
        )

        subprocess.run(
            ["python", "scripts/risk_analysis.py"],
            check=True
        )

        status_label.config(
            text="Risk Analysis Completed Successfully",
            fg="green"
        )

        messagebox.showinfo(
            "Success",
            "Risk Analysis Completed Successfully"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

# BUTTONS

# Data Cleaning Button
btn_clean = tk.Button(
    root,
    text="Run Data Cleaning",
    font=("Arial", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    width=30,
    height=2,
    command=run_cleaning
)

btn_clean.pack(pady=15)

# Knowledge Graph Button
btn_graph = tk.Button(
    root,
    text="Generate Knowledge Graph",
    font=("Arial", 14, "bold"),
    bg="#2196F3",
    fg="white",
    width=30,
    height=2,
    command=generate_graph
)

btn_graph.pack(pady=15)

# Risk Analysis Button
btn_risk = tk.Button(
    root,
    text="Run Risk Analysis",
    font=("Arial", 14, "bold"),
    bg="#f39c12",
    fg="white",
    width=30,
    height=2,
    command=run_risk_analysis
)

btn_risk.pack(pady=15)

# FOOTER

footer = tk.Label(
    root,
    text="Python • Pandas • NetworkX • Supply Chain Intelligence",
    font=("Arial", 10),
    bg="#f4f4f4",
    fg="#777777"
)

footer.pack(side="bottom", pady=20)
# START APPLICATION

root.mainloop()