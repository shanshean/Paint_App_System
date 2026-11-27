import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox
from PIL import Image, ImageDraw, ImageTk

# --------------------------
# COLOR PALETTE AND FONT
# --------------------------
PEACH_BG = "#FFE8D6"       # window background
PEACH_PANEL = "#FFD7BA"    # toolbar background
PEACH_BUTTON = "#FFBE98"   # button color
PEACH_HOVER = "#FFA877"    # button color while pressed
TEXT_COLOR = "#5C3D2E"     # text color
FONT_MAIN = ("Arial", 10, "bold")

# --------------------------
# MAIN WINDOW AND CANVAS
# --------------------------
CANVAS_WIDTH = 900
CANVAS_HEIGHT = 550

root = tk.Tk()
root.title("My Paint Application")
root.geometry("1000x700")
root.configure(bg=PEACH_BG)

# Canvas frame
canvas_frame = tk.Frame(root, bg=PEACH_BUTTON, padx=4, pady=4)
canvas_frame.pack(padx=20, pady=15)

canvas = tk.Canvas(canvas_frame, width=CANVAS_WIDTH, height=CANVAS_HEIGHT,
                   bg="white", cursor="cross", highlightthickness=0)
canvas.pack()

# Pillow image for saving
image = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), "white")
draw = ImageDraw.Draw(image)
canvas_image = None

# --------------------------
# DRAWING SETTINGS
# --------------------------
current_color = "black"
brush_size = 5
tool = "brush"
fill_shape = False
start_x = start_y = None
last_x = last_y = None
preview_shape = None

# UNDO HISTORY — stores copies of the image before each action
undo_stack = []

def save_state():
    """Save current image state before making a change — for Undo"""
    global undo_stack
    # Save a copy of the current image
    undo_stack.append(image.copy())
    # Keep stack from getting too big
    if len(undo_stack) > 50:
        undo_stack.pop(0)

# --------------------------
# TOOL FUNCTIONS
# --------------------------
def choose_color():
    """Open the color chooser"""
    global current_color, tool
    selected = colorchooser.askcolor(title="Choose a color")
    if selected[1] is not None:
        current_color = selected[1]
        tool = "brush"

def set_tool(selected_tool):
    """Change active drawing tool"""
    global tool
    tool = selected_tool

def set_quick_color(color_hex):
    """Set color instantly when a quick-color button is clicked"""
    global current_color, tool
    current_color = color_hex
    tool = "brush"

def change_brush_size(value):
    """Update brush size from slider — range 1 to 100"""
    global brush_size
    brush_size = int(float(value))

def toggle_fill():
    """Toggle filled/unfilled for shapes"""
    global fill_shape
    fill_shape = not fill_shape
    fill_btn.config(relief="sunken" if fill_shape else "raised")

# --------------------------
# UNDO FUNCTION
# --------------------------
def undo():
    """Undo the last drawing action"""
    global image, draw, undo_stack
    if undo_stack:
        image = undo_stack.pop()
        draw = ImageDraw.Draw(image)
        refresh_canvas()
    else:
        messagebox.showinfo("Undo", "Nothing to undo!")

# --------------------------
# FREEHAND DRAWING
# --------------------------
def start_drawing(event):
    """Remember mouse position when drawing starts"""
    global last_x, last_y, start_x, start_y
    last_x, last_y = event.x, event.y
    start_x, start_y = event.x, event.y
    save_state()  # Save before action for undo

def draw_motion(event):
    """Draw while mouse button is held"""
    global last_x, last_y
    color = "white" if tool == "eraser" else current_color
    if tool in ("brush", "eraser"):
        # Draw on Tkinter canvas
        canvas.create_line(last_x, last_y, event.x, event.y,
                           fill=color, width=brush_size,
                           capstyle=tk.ROUND, smooth=True)
        # Draw on Pillow image
        draw.line((last_x, last_y, event.x, event.y),
                  fill=color, width=brush_size)
        last_x, last_y = event.x, event.y
    else:
        preview_shape_drawing(event)

# --------------------------
# SHAPE DRAWING
# --------------------------
def preview_shape_drawing(event):
    """Show preview while dragging mouse"""
    global preview_shape
    if preview_shape is not None:
        canvas.delete(preview_shape)
    
    if tool == "line":
        preview_shape = canvas.create_line(
            start_x, start_y, event.x, event.y,
            fill=current_color, width=brush_size)
    
    elif tool == "rectangle":
        if fill_shape:
            preview_shape = canvas.create_rectangle(
                start_x, start_y, event.x, event.y,
                fill=current_color, outline=current_color, width=brush_size)
        else:
            preview_shape = canvas.create_rectangle(
                start_x, start_y, event.x, event.y,
                outline=current_color, width=brush_size)
    
    elif tool == "oval":
        if fill_shape:
            preview_shape = canvas.create_oval(
                start_x, start_y, event.x, event.y,
                fill=current_color, outline=current_color, width=brush_size)
        else:
            preview_shape = canvas.create_oval(
                start_x, start_y, event.x, event.y,
                outline=current_color, width=brush_size)
    
    elif tool == "triangle":
        # Calculate 3 points for triangle
        x1, y1 = start_x, start_y
        x2, y2 = event.x, start_y
        x3, y3 = (start_x + event.x) // 2, event.y
        points = x1, y1, x2, y2, x3, y3
        if fill_shape:
            preview_shape = canvas.create_polygon(
                points, fill=current_color, outline=current_color, width=brush_size)
        else:
            preview_shape = canvas.create_polygon(
                points, outline=current_color, width=brush_size)

def finish_drawing(event):
    """Save shape to Pillow image when mouse released"""
    global preview_shape
    save_state()  # Save before shape for undo
    
    if tool == "line":
        draw.line((start_x, start_y, event.x, event.y),
                  fill=current_color, width=brush_size)
    
    elif tool == "rectangle":
        coords = (start_x, start_y, event.x, event.y)
        if fill_shape:
            draw.rectangle(coords, fill=current_color, outline=current_color, width=brush_size)
        else:
            draw.rectangle(coords, outline=current_color, width=brush_size)
    
    elif tool == "oval":
        coords = (start_x, start_y, event.x, event.y)
        if fill_shape:
            draw.ellipse(coords, fill=current_color, outline=current_color, width=brush_size)
        else:
            draw.ellipse(coords, outline=current_color, width=brush_size)
    
    elif tool == "triangle":
        x1, y1 = start_x, start_y
        x2, y2 = event.x, start_y
        x3, y3 = (start_x + event.x) // 2, event.y
        points = [(x1, y1), (x2, y2), (x3, y3)]
        if fill_shape:
            draw.polygon(points, fill=current_color, outline=current_color, width=brush_size)
        else:
            draw.polygon(points, outline=current_color, width=brush_size)
    
    if tool in ("line", "rectangle", "oval", "triangle"):
        preview_shape = None
        refresh_canvas()

# --------------------------
# CANVAS MANAGEMENT
# --------------------------
def refresh_canvas():
    """Update canvas with saved Pillow image"""
    global canvas_image
    canvas.delete("all")
    canvas_image = ImageTk.PhotoImage(image)
    canvas.create_image(0, 0, anchor="nw", image=canvas_image)

def clear_canvas():
    """Clear canvas with confirmation dialog"""
    if messagebox.askyesno("Clear Canvas", "Are you sure you want to clear everything?\nThis action cannot be undone."):
        global image, draw, preview_shape, undo_stack
        image = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), "white")
        draw = ImageDraw.Draw(image)
        preview_shape = None
        undo_stack.clear()
        refresh_canvas()

# --------------------------
# OPEN AND SAVE IMAGE
# --------------------------
def open_image():
    """Open image file"""
    global image, draw
    file_path = filedialog.askopenfilename(
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp")])
    if file_path:
        try:
            opened_image = Image.open(file_path).convert("RGB")
            opened_image = opened_image.resize((CANVAS_WIDTH, CANVAS_HEIGHT))
            image = opened_image
            draw = ImageDraw.Draw(image)
            undo_stack.clear()
            refresh_canvas()
        except Exception as error:
            messagebox.showerror("Error", f"Could not open image:\n{error}")

def save_image():
    """Save drawing to file"""
    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png"),
                   ("JPEG Image", "*.jpg"),
                   ("Bitmap Image", "*.bmp")])
    if file_path:
        try:
            image.save(file_path)
            messagebox.showinfo("Saved", "Your drawing has been saved!")
        except Exception as error:
            messagebox.showerror("Error", f"Could not save image:\n{error}")

# --------------------------
# HELPER BUTTON FUNCTION
# --------------------------
def make_button(parent, text, command):
    """Create styled button"""
    return tk.Button(parent, text=text, command=command,
                     bg=PEACH_BUTTON, fg=TEXT_COLOR,
                     activebackground=PEACH_HOVER, activeforeground=TEXT_COLOR,
                     font=FONT_MAIN, relief="flat", padx=8, pady=4,
                     cursor="hand2")

# --------------------------
# TOOLBAR
# --------------------------
toolbar = tk.Frame(root, bg=PEACH_PANEL, padx=10, pady=8)
toolbar.pack(pady=5)

# --- ROW 1: Colors & Tools ---
color_button = make_button(toolbar, "🎨 Colors", choose_color)
color_button.pack(side="left", padx=4)

# Quick color buttons
quick_colors = [
    ("Black", "#000000"),
    ("Red", "#E53935"),
    ("Blue", "#1E88E5"),
    ("Green", "#43A047"),
    ("Yellow", "#FDD835"),
    ("Purple", "#8E24AA")
]
for name, hex_color in quick_colors:
    btn = tk.Button(toolbar, bg=hex_color, width=3, height=1,
                    command=lambda c=hex_color: set_quick_color(c),
                    relief="flat", cursor="hand2")
    btn.pack(side="left", padx=2)

make_button(toolbar, "Brush",
            lambda: set_tool("brush")).pack(side="left", padx=4)
make_button(toolbar, "Eraser",
            lambda: set_tool("eraser")).pack(side="left", padx=4)
make_button(toolbar, "Line",
            lambda: set_tool("line")).pack(side="left", padx=4)
make_button(toolbar, "Rectangle",
            lambda: set_tool("rectangle")).pack(side="left", padx=4)
make_button(toolbar, "Oval",
            lambda: set_tool("oval")).pack(side="left", padx=4)
make_button(toolbar, "Triangle",
            lambda: set_tool("triangle")).pack(side="left", padx=4)

fill_btn = tk.Button(toolbar, text="Fill", command=toggle_fill,
                     bg=PEACH_BUTTON, fg=TEXT_COLOR, font=FONT_MAIN,
                     relief="raised", padx=6, cursor="hand2")
fill_btn.pack(side="left", padx=4)

make_button(toolbar, "Undo", undo).pack(side="left", padx=4)

# --- ROW 2: Size & Actions ---
tk.Label(toolbar, text="Size:", bg=PEACH_PANEL,
         fg=TEXT_COLOR, font=FONT_MAIN).pack(side="left", padx=(10, 3))

size_slider = tk.Scale(toolbar, from_=1, to=100, orient="horizontal",
                       command=change_brush_size, length=120,
                       bg=PEACH_PANEL, fg=TEXT_COLOR,
                       troughcolor=PEACH_BUTTON, highlightthickness=0)
size_slider.set(5)
size_slider.pack(side="left", padx=3)

make_button(toolbar, "Clear", clear_canvas).pack(side="left", padx=4)
make_button(toolbar, "Open", open_image).pack(side="left", padx=4)
make_button(toolbar, "Save", save_image).pack(side="left", padx=4)

# --------------------------
# CONNECT MOUSE EVENTS
# --------------------------
canvas.bind("<Button-1>", start_drawing)
canvas.bind("<B1-Motion>", draw_motion)
canvas.bind("<ButtonRelease-1>", finish_drawing)

# RUN APPLICATION
root.mainloop()
