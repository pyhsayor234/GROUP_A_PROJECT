import tkinter as tk
from tkinter import filedialog
import threading
from index_builder import build_index
from search_engine import search_word

# Globals
file_name = ""
index = {}
MAX_RESULTS = 100  # show only 100 rows

# ===== Load CSV in background =====
def load_file():
    global file_name
    file_name = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
    if not file_name:
        return
    load_btn.config(state=tk.DISABLED)
    status_label.config(text="Building index... Please wait.")
    threading.Thread(target=build_index_background).start()

def build_index_background():
    global index
    try:
        index = build_index(file_name)
        status_label.config(text="CSV loaded and indexed successfully!")
    except Exception as e:
        status_label.config(text=f"Error: {e}")
    finally:
        load_btn.config(state=tk.NORMAL)

# ===== Search =====
def search():
    query = entry.get().strip()
    if not file_name:
        status_label.config(text="Load a CSV first!")
        return
    if not query:
        status_label.config(text="Enter a word to search")
        return

    results = search_word(file_name, index, query, MAX_RESULTS)
    result_box.delete(1.0, tk.END)

    if not results:
        result_box.insert(tk.END, "No results found\n")
        return

    for row in results:
        result_box.insert(tk.END, " | ".join(row) + "\n")

    if len(results) == MAX_RESULTS:
        result_box.insert(tk.END, f"\nShowing first {MAX_RESULTS} results.")

# ===== Clear =====
def clear():
    result_box.delete(1.0, tk.END)

# ===== GUI Setup =====
root = tk.Tk()
root.title("CSV Search Engine")
root.geometry("700x450")
root.configure(bg="#2C3E50")

# Title
tk.Label(root, text="CSV Search Engine", font=("Helvetica", 18, "bold"),
         fg="#ECF0F1", bg="#2C3E50").pack(pady=10)

# Load Button
load_btn = tk.Button(root, text="Load CSV", command=load_file,
                     bg="#1ABC9C", fg="white", width=20, font=("Helvetica", 12))
load_btn.pack(pady=5)

# Search input + buttons
entry_frame = tk.Frame(root, bg="#2C3E50")
entry_frame.pack(pady=10)

entry = tk.Entry(entry_frame, width=40, font=("Helvetica", 12))
entry.pack(side=tk.LEFT, padx=5)

search_btn = tk.Button(entry_frame, text="Search", command=search,
                       bg="#3498DB", fg="white", width=10)
search_btn.pack(side=tk.LEFT, padx=5)

clear_btn = tk.Button(entry_frame, text="Clear", command=clear,
                      bg="#E74C3C", fg="white", width=10)
clear_btn.pack(side=tk.LEFT, padx=5)

# Result box
frame = tk.Frame(root, bg="#2C3E50")
frame.pack(pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

result_box = tk.Text(frame, height=18, width=80, yscrollcommand=scrollbar.set,
                     bg="#34495E", fg="#ECF0F1", font=("Consolas", 11), padx=5, pady=5)
result_box.pack(side=tk.LEFT)
scrollbar.config(command=result_box.yview)

# Status label
status_label = tk.Label(root, text="No file loaded", fg="yellow", bg="#2C3E50", font=("Helvetica", 12))
status_label.pack(pady=5)

root.mainloop()