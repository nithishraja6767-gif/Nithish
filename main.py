import tkinter as tk
from time import strftime

# Create window
root = tk.Tk()
root.title("Digital Clock")
root.geometry("300x100")

# Function to update time
def update_time():
    current_time = strftime("%H:%M:%S %p")
    label.config(text=current_time)
    label.after(1000, update_time)

# Clock label
label = tk.Label(root, font=("Arial", 30), bg="black", fg="cyan")
label.pack(anchor="center")

# Start clock
update_time()

# Run app
root.mainloop()
