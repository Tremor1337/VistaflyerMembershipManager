import tkinter as tk
from tkinter import messagebox
import logging
from member import Basic, Silver, Gold

# Configure logging
logging.basicConfig(filename='membership_log.txt', level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

# Global list to store created members
all_members = []

def add_member():
    """Add a member based on user inputs from the GUI and display the benefits."""
    member_name = name_entry.get()  # Get name from input field
    try:
        earned_miles = int(miles_entry.get())  # Get miles from input field
        if earned_miles < 0:
            raise ValueError("Miles must be a non-negative integer.")
    except ValueError as ve:
        logging.error("Miles input error: %s", ve)
        messagebox.showerror("Input Error", "Please enter a non-negative integer for miles.")
        return

    member_type = membership_choice.get()  # Get selected membership type

    try:
        # Create member object based on the selected membership type
        if member_type == 'Basic':
            member = Basic(member_name, earned_miles)
        elif member_type == 'Silver':
            member = Silver(member_name, earned_miles)
        elif member_type == 'Gold':
            member = Gold(member_name, earned_miles)
        else:
            raise ValueError("Invalid membership type selected")

        all_members.append(member)  # Add the member to the global list
        benefits = member.benefits_description()  # Get benefits for the created member
        logging.info("Added %s member: %s with %d miles", member_type, member_name, earned_miles)
        messagebox.showinfo("Success", f"{member_type} member added successfully.\nBenefits: {benefits}")
    except ValueError as ve:
        logging.error("ValueError: %s", ve)
        messagebox.showerror("Error", str(ve))
    except Exception as e:
        logging.error("Unexpected error: %s", e)
        messagebox.showerror("Error", "An unexpected error occurred.")

def show_all_members():
    """Display all created members in a message box."""
    if not all_members:
        messagebox.showinfo("Members", "No members have been created yet.")
        return

    member_details = "\n".join([f"{type(member).__name__}: {member.name}, Miles: {member.miles}, Discount Rate: {member.get_discount()*100}%"
                                for member in all_members])
    messagebox.showinfo("Members List", member_details)

# Set up the main window
window = tk.Tk()
window.title("Vistaflyer Membership Manager")

# Increase the size of the GUI window
window.geometry("400x250")  # Width x Height

# Create a frame to hold all the widgets
frame = tk.Frame(window)
frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

# UI elements for member name input
tk.Label(frame, text="Name:").grid(row=0, column=0, padx=10, pady=10, sticky='e')
name_entry = tk.Entry(frame)
name_entry.grid(row=0, column=1, padx=10, pady=10)

# UI elements for member miles input
tk.Label(frame, text="Miles:").grid(row=1, column=0, padx=10, pady=10, sticky='e')
miles_entry = tk.Entry(frame)
miles_entry.grid(row=1, column=1, padx=10, pady=10)

# UI elements for membership type selection
membership_choice = tk.StringVar(value="Basic")
tk.Radiobutton(frame, text="Basic", variable=membership_choice, value="Basic").grid(row=2, column=0, padx=10, pady=10)
tk.Radiobutton(frame, text="Silver", variable=membership_choice, value="Silver").grid(row=2, column=1, padx=10, pady=10)
tk.Radiobutton(frame, text="Gold", variable=membership_choice, value="Gold").grid(row=2, column=2, padx=10, pady=10)

# Button to add a new member
add_button = tk.Button(frame, text="Add Member", command=add_member)
add_button.grid(row=3, column=0, columnspan=3, pady=10)

# Button to display all members
show_button = tk.Button(frame, text="Show Members", command=show_all_members)
show_button.grid(row=4, column=0, columnspan=3, pady=10)

# Start the event loop to run the application
window.mainloop()
