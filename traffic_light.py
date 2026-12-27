import tkinter as tk

def change_light():
    global current_light, cycles

    # Reset all lights to grey
    canvas.itemconfig(red_light, fill="grey")
    canvas.itemconfig(yellow_light, fill="grey")
    canvas.itemconfig(green_light, fill="grey")

    if current_light == 0:
        canvas.itemconfig(red_light, fill="red")
        
        current_light = 1

    elif current_light == 1:
        canvas.itemconfig(yellow_light, fill="yellow")
        current_light = 2

    else:
        canvas.itemconfig(green_light, fill="green")
        current_light = 0
        cycles += 1

        if cycles == 2:
            return

    root.after(2000, change_light)


root = tk.Tk()
root.title("Traffic Light")

canvas = tk.Canvas(root, width=150, height=350, bg="lightgrey")
canvas.pack()

# Traffic light body
canvas.create_rectangle(40, 20, 110, 320, fill="black")

# Create three circles
red_light = canvas.create_oval(50, 40, 100, 90, fill="grey")
yellow_light = canvas.create_oval(50, 130, 100, 180, fill="grey")
green_light = canvas.create_oval(50, 220, 100, 270, fill="grey")

current_light = 0
cycles = 0

change_light()

root.mainloop()
