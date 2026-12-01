import tkinter as tk

window = tk.Tk()
window.geometry("300x200")
window.configure(bg="#95b910") 
window.resizable(True, True)

tk.Label(window, text="Top", bg="lightblue").pack(fill="x")
tk.Label(window, text="Middle", bg="lightgreen").pack(fill="both", expand=True)
tk.Label(window, text="Bottom", bg="lightpink").pack(fill="x")

button_row = tk.Frame(window)
button_row.pack(pady=10)

tk.Button(button_row, text="OK").pack(side="left", padx=5)
tk.Button(button_row, text="Cancel").pack(side="left", padx=90)

label = tk.Label(
    window,
    text="Welcome!",
    font=("Arial", 18, "bold"),
    fg="white",          # text color
    bg="#2b6cb0",        # background color
    padx=20, pady=10,    # space inside the label
)
label.pack(pady=10)

window.mainloop()