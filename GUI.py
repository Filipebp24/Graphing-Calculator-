import tkinter as tk 
import calc 

root = tk.Tk()
root.title("Graphing Calculator")


def add_to_list(event=None):
    text = entry.get()
    if text:
        text_list.insert(tk.END, text)
        entry.delete(0, tk.END)
        calc.EllipseCalc(text, canvas_frame, text_box)
            
        
    return text

def get_text():
    return entry.get()

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

frame = tk.Frame(root)
frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

frame.columnconfigure(0, weight=1)
frame.rowconfigure(1, weight=1)

entry = tk.Entry(frame)
entry.grid(row=0, column=0, sticky="ew")

entry.bind("<Return>", add_to_list)

entry_btn = tk.Button(frame, text="Add", command=add_to_list)
entry_btn.grid(row=0, column=1)

text_list = tk.Listbox(frame)
text_list.grid(row=1, column=0, columnspan=2, sticky="nsew")

text_frame = tk.Frame(root)
text_frame.grid(row=1, column=2, sticky="nsew", padx=5, pady=5)

text_frame.columnconfigure(1, weight=1)
text_frame.rowconfigure(1, weight=1)

text_box = tk.Text(text_frame)
text_box.pack(fill = tk.BOTH, expand=True)

canvas_frame = tk.Frame(root)
canvas_frame.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
root.rowconfigure(1, weight=2)

root.mainloop()
