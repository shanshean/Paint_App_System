# Paint Brush System

> A desktop paint application built with Python and Tkinter — draw, color, save, and create!

---

## Project Overview

Paint Brush System is a fully functional drawing application that allows users to draw freely on a canvas,<br> select colors, adjust brush sizes, use an eraser, draw shapes, undo actions, <br>and save or open image files. The interface uses a warm peach color palette for <br>a clean and friendly user experience.

---

## Core Features

| Feature | Description |
|---------|-------------|
| **Freehand Drawing** | Click and drag on the canvas to draw smooth lines |
| **Color Selection** | Choose any color using the color picker dialog |
| **Adjustable Brush Size** | Control the thickness of your drawing tool |
| **Eraser Tool** | Remove marks by painting with white |
| **Basic Shapes** | Draw lines, rectangles, ovals, and triangles |
| **Clear Canvas** | Reset the canvas to a blank page |
| **Open Image** | Load existing image files onto the canvas |
| **Save Image** | Export your drawing as PNG, JPG, or BMP files |

---

## Changed Features Implemented

### Larger Brush Range
**What was modified:**
The original code limited brush size to a maximum of 30 pixels. <br>I modified the slider setting so it now ranges from 1 to 100 pixels, giving users more flexibility.<br> Since both the Tkinter canvas and Pillow image use<br> the same brush size value, the saved image always matches exactly what appears on screen

**How it works:**
The brush size slider was modified to allow values from 1 to 100 pixels instead of the original limit of 30. When the user moves the slider, the  change_brush_size()  function updates the  brush_size  variable instantly. This value is then used when drawing both on the Tkinter canvas and on the saved Pillow image, so the stroke thickness appears exactly the same on screen and in the saved file.

---

![Before Code: <br>](Beforebrush.png)<br>

---

![After Code: <br>](Afterbrush.png)<br>

---

![Result: <br>](Sizebrush.png)<br>

---

### Clear Button Function
**What was modified:**
The original  clear_canvas()  function erased the canvas immediately when clicked. <br>I modified it to display a confirmation dialog before clearing, giving users a chance to cancel the action. <br>I also cleared the undo history so users cannot restore previous drawings after the canvas has been cleared.
 
**How It Works:**
When the Clear button is clicked, a message box appears with Yes and No options. If the user clicks Yes, the canvas is replaced with a blank white image and the undo stack is cleared. <br>If the user clicks No, the dialog closes and nothing is deleted. This prevents accidental loss of work.<br>

---

![Before Code: <br>](Beforeclear.png)<br>

---

![After Code: <br>](Afterclear.png)<br>

---

![Result: <br>](Clear.png)<br>

---

## Additional Features Implemented

### Undo Button
**What was added:**
I added an undo system that saves a copy of the current image before every drawing action. When the Undo button is clicked, the most recent change is reversed by restoring the previously saved image state. This works for both freehand drawing and shapes, and a message appears if there is nothing to undo.

**How It Works:**
- An  undo_stack  list saves a copy of the image before every drawing action
​- When Undo is clicked, the previous image state is restored
- If there is nothing to undo, a message informs the user

---

![Added Function Code: <br>](Undovar.png)<br>

---

![Added Button Code: <br>](UndoFunc1.png)<br>

---

![Added Button Code: <br>](UndoFunc2.png)<br>

---

![Added Button Code: <br>](UndoSave.png)<br>

---

![Added Button Code: <br>](Undobutton.png)<br>

---

![Result: <br>](Undo.png)<br>

---

### Fill Button
**What was modified:**
I added a Fill toggle button that users can turn on or off. When Fill is active, rectangles, ovals, and triangles are drawn as solid shapes filled with the current color instead of just outlines. This setting affects both the preview shown while dragging and the final shape saved to the image file.

**How It Works:**
- Click the Fill button to toggle filled mode ON or OFF
- When ON: rectangles, ovals, and triangles are filled with the current color
- When OFF: shapes appear as outlines only
- The setting applies to both the preview on canvas and the saved image

---
  
![Added Function Code: <br>](FillVar.png)<br>

---

![Added Button Code: <br>](FillFunc.png)<br>

---

![Added Button Code: <br>](FillShape.png)<br>

---

![Added Button Code: <br>](FillSaveShape.png)<br>

---

![Added Button Code: <br>](FillButton.png)<br>

---

![Result: <br>](Fill.png)<br>

---

### Triangle Tool
**What was modified:**
I added a new Triangle shape tool. When users click and drag on the canvas, a live preview of the triangle appears. Once they release the mouse, the triangle is permanently drawn and saved to the image. It works with both outline and filled modes.

**How It Works:**
- Click and drag on the canvas to define the triangle's size
- A live preview appears while dragging the mouse
- When released, the triangle is permanently drawn and saved
- Supports both outline and filled modes

---

![Added Function Code: <br>](TrianglePreview.png)<br>

---

![Added Button Code: <br>](TriangleSave.png)<br>

---

![Added Button Code: <br>](TriangleButton.png)<br>

---

![Result: <br>](Triangle.png)<br>

---

### Six Quick Color Buttons
**What was modified:**
I added six small color buttons that appear directly on the toolbar: black, red, blue, green, yellow, and purple. Clicking any of these buttons instantly changes the drawing color, so users don't need to open the full color picker for commonly used colors.

**How It Works:**
- Six buttons display: Black, Red, Blue, Green, Yellow, Purple
- Click any button → drawing color changes immediately
- No need to open the full color picker

---

![Added Function Code: <br>](Quckcolorfunction.png)<br>

---

![Added Button Code: <br>](Quickcolorbutton.png)<br>

---

![Result: <br>](QuickColor.png)<br>

---
