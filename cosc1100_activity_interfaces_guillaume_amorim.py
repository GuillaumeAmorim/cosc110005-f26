# Made by: Guillaume Amorim
# December/01/2026
# Class: Intro to programming, COSC1100
# In class activity: User Interfaces

# THE PROBLEM:
# There is growing debate about speed limits on Ontario highways,
# particularly in light of the recent increases on some of the 400-series
# highways and pressure from organizations like stop100.ca .
# • To make a partial case about when passing is necessary, we are
# asked to prepare a GUI-based application that will accept from a
# user their current driving speed and their desired driving speed and
# show how much faster a driver would actual arrive.
# • Additionally the user should have some way to reset the form to its
# original state, prior to entry of a length and width as well as a clear
# way to close the form and end the application.
# • This app must integrate well into a standard Windows environment
# with regard to style, colour, helpfulness and keyboard access.

# INPUTS:
# Current driving speed
# Desired driving speed
# Distance of driving
# A way to reset the form to its original state
# A way to close the form and end application

# OUTPUTS: 
# How much faster a driver would actually arrive.
# Output will be shown in minutes to determine how much faster the driver would arrive.

# PLAN(PSEUDOCODE):
# 0. Get the texts from current_speed, desired_speed and desired_distance inside a empty stored value ().
# 1. Convert text inputs into decimal numbers, make use of (float)
# 2. Validations, numbers greater than 0, if not show error message
# 3. Calculate to get the current travel time: distance / current_speed
# 4. Calculate to get the desired travel time: distance / desired_speed
# 5. Substract current travel time by desired travel time
# 6. Multiply the times froms step 5: by 60 so we convert hours into minutes.
# 7. Display the results in the output label
# 8. Allow user to exit program (root.destroy)
# 9. Defined a reset function so that the user can reset the form.

import tkinter as tk
from tkinter import ttk


def calculate():

    # 0 & 1. Get texts and convert to decimal numbers. I added a validation for empty text and letters.
    try:
        current = float(ent_current.get())
        desired = float(ent_desired.get())
        distance = float(ent_distance.get())
    except ValueError:
        lbl_output.config(text="Enter numbers only")
        return

    # 2. Validate numbers are greater than 0
    if current <= 0 or desired <= 0 or distance <= 0:
        lbl_output.config(text="Must be > 0")
        return

    # 3, 4, 5 & 6. Calculate difference in minutes
    minutes = ((distance / current) - (distance / desired)) * 60

    # 7. Display result
    lbl_output.config(text=f"{minutes:.1f} mins faster")

# Defined a reset function so that the user can reset the form.
def reset():
    ent_current.delete(0, tk.END)
    ent_desired.delete(0, tk.END)
    ent_distance.delete(0, tk.END)
    lbl_output.config(text="---")

# This is where the main window is created
root = tk.Tk()
root.title("Speed Difference Calculator")
root.geometry("380x190")

# Input rows: label on the left and entry on the right
ttk.Label(root, text="Current Speed (km/h):").grid(row=0, column=0, padx=5, pady=4)
ent_current = ttk.Entry(root)
ent_current.grid(row=0, column=1)

ttk.Label(root, text="Desired Speed (km/h):").grid(row=1, column=0, padx=5, pady=4)
ent_desired = ttk.Entry(root)
ent_desired.grid(row=1, column=1)

ttk.Label(root, text="Distance (km):").grid(row=2, column=0, padx=5, pady=4)
ent_distance = ttk.Entry(root)
ent_distance.grid(row=2, column=1)

# Output row: shows the result of the calculation
ttk.Label(root, text="Time Saved:").grid(row=3, column=0, padx=5, pady=4)
lbl_output = ttk.Label(root, text="---")
lbl_output.grid(row=3, column=1)

# Buttons
ttk.Button(root, text="Calculate", command=calculate).grid(row=4, column=0, pady=8)
ttk.Button(root, text="Reset", command=reset).grid(row=4, column=1)
ttk.Button(root, text="Exit", command=root.destroy).grid(row=5, column=0, columnspan=2)

root.mainloop()

# DESKCHECK:
#
# If we input:
# Current Speed: 100
# Desired Speed: 120
# Distance(km): 50 
# If we click Calculate we should get 5.0 minutes faster because 50km / 100km/h = 0.5 * 60 = 30 minutes
# Meanwhile 50km / 120km/h = 0.4167 * 60 = 25 minutes.
# According to the calculation, we saved 5 minutes which confirms the program's calculation
#
# For validations we should not get any crashes for typing letters or leaving the boxes empty.
# After testing, we do not get a crash and the program tells us that we can only type numbers only.
# Error message: Must be > 0 happens if we input 0 or any negative number on all boxes which is correct.