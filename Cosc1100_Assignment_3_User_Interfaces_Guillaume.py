# Made by: Guillaume Amorim
# December/06/2026
# Class: Intro to programming, COSC1100
# Assignment 3: User Interfaces

# CITATIONS and AI use:
# Used previous class excercise: User Interfaces as the baseline.
# https://peps.python.org/pep-0008/ to closely follow PEP8 formatting guidelines.
# https://www.youtube.com/watch?v=BSfbjrqIw20 for help with grid layouts.
# https://www.youtube.com/watch?v=vSw6cm1VfLY  for help with integrading math into python for radius
# Clause (Anthropic), used to help debugging any missed issues: Found missing Caps lock validation for keyboard only operations.

# PROBLEM:
# For this assignment create a user interface using Python with Tkinter. The
# user interface is a window that will determine the appropriate number of slices to cut the pizza into, and then
# calculate and output the area of the resulting slices.
# The user should be allowed to enter a diameter in inches in a text box and click on a button to cause the
# calculation and results to be displayed in labels on the form. The calculations will only happen when a valid
# numeric diameter is entered, where the diameter must be between 6 and 36 inches, inclusive. 
# If the entry is not numeric or out of range, an error message should be displayed to the user when they attempt the calculation.
# Additionally, the user should have an option for clicking a button to clear the form of all of its entries and results
# (or error messaging), and ultimately setting the form to its default state for new entries. The user should also
# have the capability to click a button that would close the window and end the program (in addition to Windows’
# default “x”).

# INPUTS:
# User input for pizza inches must fall between 6 and 36, inclusive.

# OUTPUTS:
# Area of resulting slices after the slices are cut within the pizza diameter range:
#   Diameters of 6” to < 8” output: cut into four slices.
#   Diameters of 8” to < 12” output: cut into six slices.
#   Diameters of 12” to < 14” output: cut into eight slices.
#   Diameters of 14” to < 16” output: cut into ten slices.
#   Diameters of 16” to < 20” output: cut into twelve slices.
#   Diameters of 20” and up to 36” output: cut into sixteen slices.
# If non-numeric input: displays "ERROR: Please enter a numeric diameter."
# If input is out of the range: displays "ERROR: Diameter must be between 6 and 36 inches."

# PLAN(PSEUDOCODE):
# 0. Import math to match problem output description, import tkinter, and import Hovertip for popup tooltips
# 1. Defining constants:
#       - Min Diameter = 6.0, Max Diameter = 36.0
# 2. Define calculate (event=None):
#       - Get the user input from the entry box and convert to a float.
#       - If it is non-numeric, show the error in red3 font, clear the labels, put cursor back in the entry (focus)
#       - If diameter is < MIN_DIAMETER or diameter > MAX_DIAMETER, show the error in red3 font, clear area label, focus the entry box.
#       - Follow assignment requirement of successive if/elif statements to determine the slice count by size
#       - Translate calculation into code:
#       - radius = diameter / 2
#       - area = (math.pi * (radius ** 2)) / slices
#       - Display slice count and slice area in labels.
# 3. Define clear(event=None):
#       - Clears the entry box and both output labels, reset text color to black and set cursor back on entry box.
# 4. Define exit_program(event=None):
#       - Close the window and end the program.
# 5. GUI window interface build:
#       - Create the main window, the prompt label, diameter entry, 
#         the two results displayed labels and the three buttons (Calculate, Clear, and Exit)
#       - Using the grid layout:
#           Row 0: diameter label and entry
#           Row 1: slice count label
#           Row 2: slice area label
#           Row 3: Calculate, Clear and Exit buttons
#       - Add Hovertip popup tooltips to the entry box and buttons to help user
#       - Bind all buttons into keyboard shortcuts.
# 6. Set initial cursor focus to entry box and start mainloop().

# PROGRAM:

import math
import tkinter as tk
from idlelib.tooltip import Hovertip

# CONSTANTS:
MIN_DIAMETER = 6.0
MAX_DIAMETER = 36.0


def calculate(event=None):
    """Validate the diameter, then display the slice count and slice area."""
    # Get user input and validate numeric type
    try:
        diameter = float(entry_diameter.get())
    except ValueError:
        label_slices.config(text="ERROR: Please enter a numeric diameter.", fg="red3")
        label_area.config(text="")
        entry_diameter.focus_set()
        return

    # Validate that the diameter is within the allowed range
    if diameter < MIN_DIAMETER or diameter > MAX_DIAMETER:
        label_slices.config(text="ERROR: Diameter must be between 6 and 36 inches.", fg="red3")
        label_area.config(text="")
        entry_diameter.focus_set()
        return

    if diameter < 8:
        slices = 4
    elif diameter < 12:
        slices = 6
    elif diameter < 14:
        slices = 8
    elif diameter < 16:
        slices = 10
    elif diameter < 20:
        slices = 12
    else:
        slices = 16

    # Calculation for radius and individual slice area
    radius = diameter / 2
    area = (math.pi * (radius ** 2)) / slices

    # Display formatted slice count and area
    label_slices.config(text=f'A {diameter:g}" pizza is cut into {slices} slices.', fg="black")
    label_area.config(text=f'Each slice has an area of {area:.2f}" squared.')


def clear(event=None):
    """Clear the entry and output labels, then put the cursor back in the entry."""
    entry_diameter.delete(0, tk.END)
    label_slices.config(text="", fg="black")
    label_area.config(text="")
    entry_diameter.focus_set()


def exit_program(event=None):
    """Close the window and end the program."""
    window.destroy()


# GUI window and widgets
window = tk.Tk()
window.title("Pizza Cutting Calculator")
window.configure(padx=12, pady=12)

label_diameter = tk.Label(window, text="Pizza Diameter (inches):")
label_diameter.grid(row=0, column=0, sticky="w", pady=4)
entry_diameter = tk.Entry(window, width=15)
entry_diameter.grid(row=0, column=1, columnspan=2, sticky="ew", pady=4)

label_slices = tk.Label(window, text="", anchor="w", width=42)
label_slices.grid(row=1, column=0, columnspan=3, sticky="w", pady=2)

label_area = tk.Label(window, text="", anchor="w", width=42)
label_area.grid(row=2, column=0, columnspan=3, sticky="w", pady=(2, 10))

button_calculate = tk.Button(window, text="Calculate", underline=0, command=calculate)
button_calculate.grid(row=3, column=0, sticky="ew", padx=2)

button_clear = tk.Button(window, text="Clear", underline=1, command=clear)
button_clear.grid(row=3, column=1, sticky="ew", padx=2)

button_exit = tk.Button(window, text="Exit", underline=1, command=exit_program)
button_exit.grid(row=3, column=2, sticky="ew", padx=2)

# Hovertips to visually aid user
Hovertip(entry_diameter, "Enter diameter between 6 and 36 inches.")
Hovertip(button_calculate, "Calculate slices and area (Enter or Alt+C)")
Hovertip(button_clear, "Clear form (Alt+L)")
Hovertip(button_exit, "Exit program (Alt+X)")

# Included commands for keyboard-only operations, validated for Caps Lock
window.bind("<Return>", calculate)
window.bind("<Alt-c>", calculate)
window.bind("<Alt-C>", calculate)
window.bind("<Alt-l>", clear)
window.bind("<Alt-L>", clear)
window.bind("<Alt-x>", exit_program)
window.bind("<Alt-X>", exit_program)

entry_diameter.focus_set()
window.mainloop()

# DESKCHECK:
# Commands for keyboard-only operations work.
# Following the assignment requirements of:
#   "A 17.25" pizza is cut into 12 slize." Output is matched.
#   "Each slice has an area of 19.48" squared." Output is matched.
# Input < 6 and > than 36 gives ERROR: Diameter must be between 6 and 36 inches. In red3 font.
# Entering letters gives ERROR: Please enter a numeric diameter.
# Calculate, Clear and Exit buttons all work.