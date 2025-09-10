import tkinter as tk
from tkinter import messagebox
import numpy as np

# --- Helper Functions ---
def create_matrix_entries(frame, rows, cols):
    """Create a grid of entry widgets for a matrix"""
    entries = []
    for r in range(rows):
        row_entries = []
        for c in range(cols):
            e = tk.Entry(frame, width=5)
            e.grid(row=r, column=c, padx=2, pady=2)
            row_entries.append(e)
        entries.append(row_entries)
    return entries

def read_matrix(entries):
    """Read values from entry widgets and convert to numpy array"""
    try:
        matrix = []
        for row in entries:
            matrix.append([float(e.get()) for e in row])
        return np.array(matrix)
    except:
        return None

def show_result(result):
    result_text.config(state=tk.NORMAL)
    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, str(result))
    result_text.config(state=tk.DISABLED)

# --- Matrix Operations ---
def add_matrices():
    A = read_matrix(matrix_a_entries)
    B = read_matrix(matrix_b_entries)
    if A is None or B is None:
        messagebox.showerror("Error", "Invalid matrix input.")
        return
    if A.shape != B.shape:
        messagebox.showerror("Error", "Matrices must have same shape to add.")
        return
    show_result(A + B)

def subtract_matrices():
    A = read_matrix(matrix_a_entries)
    B = read_matrix(matrix_b_entries)
    if A is None or B is None:
        messagebox.showerror("Error", "Invalid matrix input.")
        return
    if A.shape != B.shape:
        messagebox.showerror("Error", "Matrices must have same shape to subtract.")
        return
    show_result(A - B)

def multiply_matrices():
    A = read_matrix(matrix_a_entries)
    B = read_matrix(matrix_b_entries)
    if A is None or B is None:
        messagebox.showerror("Error", "Invalid matrix input.")
        return
    if A.shape[1] != B.shape[0]:
        messagebox.showerror("Error", "Columns of A must equal rows of B to multiply.")
        return
    show_result(np.matmul(A, B))

def transpose_matrix_a():
    A = read_matrix(matrix_a_entries)
    if A is None:
        messagebox.showerror("Error", "Invalid matrix input.")
        return
    show_result(A.T)

def transpose_matrix_b():
    B = read_matrix(matrix_b_entries)
    if B is None:
        messagebox.showerror("Error", "Invalid matrix input.")
        return
    show_result(B.T)

def determinant_matrix_a():
    A = read_matrix(matrix_a_entries)
    if A is None:
        messagebox.showerror("Error", "Invalid matrix input.")
        return
    if A.shape[0] != A.shape[1]:
        messagebox.showerror("Error", "Matrix must be square for determinant.")
        return
    show_result(np.linalg.det(A))

def determinant_matrix_b():
    B = read_matrix(matrix_b_entries)
    if B is None:
        messagebox.showerror("Error", "Invalid matrix input.")
        return
    if B.shape[0] != B.shape[1]:
        messagebox.showerror("Error", "Matrix must be square for determinant.")
        return
    show_result(np.linalg.det(B))

# --- Dynamic Matrix Creation ---
def generate_matrices():
    global matrix_a_entries, matrix_b_entries
    for widget in matrix_a_frame.winfo_children():
        widget.destroy()
    for widget in matrix_b_frame.winfo_children():
        widget.destroy()

    try:
        rows_a = int(rows_a_entry.get())
        cols_a = int(cols_a_entry.get())
        rows_b = int(rows_b_entry.get())
        cols_b = int(cols_b_entry.get())
    except:
        messagebox.showerror("Error", "Invalid row/column input.")
        return

    matrix_a_entries = create_matrix_entries(matrix_a_frame, rows_a, cols_a)
    matrix_b_entries = create_matrix_entries(matrix_b_frame, rows_b, cols_b)

# --- GUI ---
root = tk.Tk()
root.title("Dynamic Matrix Operations Tool")
root.geometry("900x700")

# Frame for matrix dimensions
dim_frame = tk.Frame(root)
dim_frame.pack(pady=10)

tk.Label(dim_frame, text="Matrix A Rows:").grid(row=0, column=0)
rows_a_entry = tk.Entry(dim_frame, width=5)
rows_a_entry.grid(row=0, column=1)
tk.Label(dim_frame, text="Cols:").grid(row=0, column=2)
cols_a_entry = tk.Entry(dim_frame, width=5)
cols_a_entry.grid(row=0, column=3)

tk.Label(dim_frame, text="Matrix B Rows:").grid(row=1, column=0)
rows_b_entry = tk.Entry(dim_frame, width=5)
rows_b_entry.grid(row=1, column=1)
tk.Label(dim_frame, text="Cols:").grid(row=1, column=2)
cols_b_entry = tk.Entry(dim_frame, width=5)
cols_b_entry.grid(row=1, column=3)

tk.Button(dim_frame, text="Generate Matrices", command=generate_matrices).grid(row=0, column=4, rowspan=2, padx=10)

# Frames for matrix entries
matrix_frame = tk.Frame(root)
matrix_frame.pack(pady=10)

matrix_a_frame = tk.LabelFrame(matrix_frame, text="Matrix A")
matrix_a_frame.pack(side=tk.LEFT, padx=20)

matrix_b_frame = tk.LabelFrame(matrix_frame, text="Matrix B")
matrix_b_frame.pack(side=tk.LEFT, padx=20)

# Operations buttons
ops_frame = tk.Frame(root)
ops_frame.pack(pady=10)

tk.Button(ops_frame, text="Add", command=add_matrices, width=15).grid(row=0, column=0, padx=5, pady=5)
tk.Button(ops_frame, text="Subtract", command=subtract_matrices, width=15).grid(row=0, column=1, padx=5, pady=5)
tk.Button(ops_frame, text="Multiply", command=multiply_matrices, width=15).grid(row=0, column=2, padx=5, pady=5)
tk.Button(ops_frame, text="Transpose A", command=transpose_matrix_a, width=15).grid(row=1, column=0, padx=5, pady=5)
tk.Button(ops_frame, text="Transpose B", command=transpose_matrix_b, width=15).grid(row=1, column=1, padx=5, pady=5)
tk.Button(ops_frame, text="Determinant A", command=determinant_matrix_a, width=15).grid(row=2, column=0, padx=5, pady=5)
tk.Button(ops_frame, text="Determinant B", command=determinant_matrix_b, width=15).grid(row=2, column=1, padx=5, pady=5)

# Result frame
result_frame = tk.Frame(root)
result_frame.pack(pady=10, fill=tk.BOTH, expand=True)
tk.Label(result_frame, text="Result").pack()
result_text = tk.Text(result_frame, height=10, state=tk.DISABLED)
result_text.pack(fill=tk.BOTH, expand=True)

root.mainloop()
