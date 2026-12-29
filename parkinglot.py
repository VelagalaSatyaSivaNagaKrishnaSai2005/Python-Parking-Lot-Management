import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk
import re
import uuid
from datetime import datetime
from PIL import Image, ImageTk

class ParkingLotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Parking Lot Management System")
        self.root.geometry("1200x700")

        # Create a frame for the front page
        self.front_page_frame = tk.Frame(self.root)
        self.front_page_frame.pack(fill=tk.BOTH, expand=True)

        # Load the image
        self.image = Image.open("bgtitle.png")  # Replace with your image path
        self.image = self.image.resize((1200, 700), Image.LANCZOS)  # Set your desired width and height here
        self.photo = ImageTk.PhotoImage(self.image)

        self.image_label = tk.Label(self.front_page_frame, image=self.photo)
        self.image_label.pack(fill=tk.BOTH, expand=True)

                # Create a frame to hold both buttons over the image
        self.button_frame = tk.Frame(self.front_page_frame, bg="#A6A5A4")
        self.button_frame.place(relx=0.5, rely=0.78, anchor='center')  # Center the button frame

        # Get Started button
        self.get_started_button = tk.Button(self.button_frame, text="Get Started", bg="green", fg="white", font=("Helvetica", 16), command=self.show_main_interface)
        self.get_started_button.pack(side=tk.LEFT)

        # Exit button
        self.exit_button = tk.Button(self.button_frame, text="Exit", bg="red", fg="white", font=("Helvetica", 16), command=self.root.destroy)
        self.exit_button.pack(side=tk.LEFT, padx=20)
        
        
    def show_main_interface(self):
        self.front_page_frame.pack_forget()
         # Create a grid layout
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)

        # Create a frame for the buttons on the left
        self.left_frame = tk.Frame(self.root, bg="#FF7B89", width=200)
        self.left_frame.grid(row=0, column=0, sticky="ns")

        # Create buttons
        self.home_button = tk.Button(self.left_frame, text="Home", bg="#bdc3c7",font=("Arial", 16, "bold"), command=self.home)
        self.home_button.pack(fill=tk.BOTH, expand=True)

        self.add_vehicle_button = tk.Button(self.left_frame, text="Add Vehicle", bg="#bdc3c7", font=("Arial", 16, "bold"), command=self.open_vehicle_form)
        self.add_vehicle_button.pack(fill=tk.BOTH, expand=True)

        self.manage_vehicle_button = tk.Button(self.left_frame, text="Manage Vehicle", bg="#bdc3c7", font=("Arial", 16, "bold"), command=self.manage_vehicle)
        self.manage_vehicle_button.pack(fill=tk.BOTH, expand=True)

        # Create a frame for the parking slots on the right
        self.right_frame = tk.Frame(self.root, bg="#004E9A")
        self.right_frame.grid(row=0, column=1, sticky="nsew")

        # Initialize slot tracking
        self.slots = []
        self.occupied_slots={}
        self.create_parking_slots()
       
        self.rate_per_hour = 50      
    def create_parking_slots(self):
        for i in range(10):
            row = []
            for j in range(10):
                slot_number = i * 10 + j + 1
                slot_text = f"Slot {slot_number}\nNone"
                slot = tk.Label(self.right_frame,
                                text=slot_text,
                                borderwidth=2,
                                relief="groove",
                                width=12,
                                height=4,
                                bg="#041B2D",
                                fg="white",
                                font=("Arial", 12, "bold"))
  
                slot.grid(row=i, column=j, padx=5, pady=5)
                row.append(slot)
            self.slots.append(row)
       
        # Configure grid weights
        for i in range(10):
            self.right_frame.grid_rowconfigure(i, weight=1)
            self.right_frame.grid_columnconfigure(i, weight=1)
        # Create a back button
        self.back_button = tk.Button(self.right_frame, text="Back", bg="#FF7B89", font=("Arial", 16, "bold"), command=self.show_front_page)
        self.back_button.grid(row=10, column=0, columnspan=10, padx=5, pady=5)
        
    def show_front_page(self):
        # Hide parking slots page and left buttons frame
        for widget in self.right_frame.winfo_children():
            widget.grid_forget()
        self.right_frame.grid_forget()
        self.left_frame.grid_forget()
        self.front_page_frame.grid(row=0, column=0, columnspan=2, sticky="nsew")

    def home(self):
        # Hide the form and reset the background color
        if hasattr(self, 'vehicle_form_frame'):
            self.vehicle_form_frame.grid_forget()
        if hasattr(self, 'remove_vehicle_frame'):
            self.remove_vehicle_frame.grid_forget()

        self.right_frame.config(bg="#004E9A") 
        self.show_parking_slots()
        self.back_button.grid(row=10, column=0, columnspan=10, padx=5, pady=5)  
        

    def open_vehicle_form(self):
        # Hide parking slots when showing the form
        self.hide_parking_slots()  
        self.create_vehicle_form()
        self.back_button.grid_forget()  


    def create_vehicle_form(self):
        # Clear any other form
        if hasattr(self, 'remove_vehicle_frame'):
            self.remove_vehicle_frame.grid_forget()

        self.right_frame.config(bg="black")
        self.vehicle_form_frame = tk.Frame(self.right_frame, bg="black")
        self.vehicle_form_frame.grid(row=0, column=0, sticky="nsew")

        tk.Label(self.vehicle_form_frame, text="Enter your name:", bg="black", fg="white", font=("Helvetica", 20)).pack(anchor="w", padx=40, pady=(50, 5))
        self.name_entry = tk.Entry(self.vehicle_form_frame, bg="black", fg="white", font=("Helvetica", 18), width=40, bd=3, highlightthickness=2, highlightbackground="white")
        self.name_entry.pack(fill=tk.X, padx=40, pady=(10, 30))

        tk.Label(self.vehicle_form_frame, text="Enter your vehicle number:", bg="black", fg="white", font=("Helvetica", 20,)).pack(anchor="w", padx=40, pady=(20, 5))
        self.vehicle_number_entry = tk.Entry(self.vehicle_form_frame, bg="black", fg="white", font=("Helvetica", 18), width=40, bd=3, highlightthickness=2, highlightbackground="white")
        self.vehicle_number_entry.pack(fill=tk.X, padx=40, pady=(10, 30))

        tk.Label(self.vehicle_form_frame, text="Enter the type of vehicle :", bg="black", fg="white", font=("Helvetica", 20)).pack(anchor="w", padx=40, pady=(20, 5))
        self.vehicle_type_var = tk.StringVar()
        self.vehicle_type_combobox = ttk.Combobox(self.vehicle_form_frame, textvariable=self.vehicle_type_var,
                                                    values=["2-Wheeler", "4-Wheeler", "3-wheeler"], state="readonly", font=("Helvetica", 18))
        self.vehicle_type_combobox.pack(fill=tk.X, padx=40, pady=(10, 30))

        self.submit_button = tk.Button(self.vehicle_form_frame, text="Submit", bg="green", fg = "white",command=self.submit_vehicle, font=("Helvetica", 16,'bold'), padx=20, pady=10)
        self.submit_button.pack(pady=20)

       # Create the ticket frame on the right side of the form
        self.ticket_frame = tk.Frame(self.right_frame, bg="black")
        self.ticket_frame.grid(row=0, column=1, sticky="nsew")  # Adjust grid settings
        self.ticket_frame.grid_remove()

       # Add a label to the ticket frame to display the ticket information
        self.ticket_label = tk.Label(self.ticket_frame, text="", font=("Helvetica", 14), bg="black", fg="white", justify="left")
        self.ticket_label.pack(anchor="nw", padx=30, pady=60)

    def hide_parking_slots(self):
        for slot in self.slots:
            for label in slot:
                label.grid_forget()

    def submit_vehicle(self):
        valid_state_codes = [
        'AP', 'AR', 'AS', 'BR', 'CH', 'CT', 'DL', 'GA', 'GJ', 'HR', 'HP', 'JH', 'JK', 'KA', 'KL', 'LD', 'MH',
        'ML', 'MN', 'MP', 'MZ', 'NL', 'OD', 'PB', 'PY', 'RJ', 'SK', 'TN', 'TR', 'TS', 'UK', 'UP', 'WB'
        ]
        name = self.name_entry.get().strip()
        vehicle_number = self.vehicle_number_entry.get().strip()
        vehicle_type = self.vehicle_type_var.get()

        # Vehicle number pattern (check for valid Indian vehicle number format)
        vehicle_number_pattern = r"^[A-Z]{2}[0-9]{2}[A-Z]{2}[0-9]{4}$"

        if name and vehicle_number and vehicle_type:
            state_code = vehicle_number[:2]  # Extract the first two characters (state code)
            if state_code in valid_state_codes:
                if re.match(vehicle_number_pattern, vehicle_number):
                    if any(vehicle_number == vehicle_info[1] for vehicle_info in self.occupied_slots.values()):
                        messagebox.showerror("Error", "Vehicle number already exists. Please use a different vehicle number.")
                        return 
                    slot_index = self.find_empty_slot()
                    if slot_index is not None:
                        row, col = divmod(slot_index, 10)
                        entry_time = datetime.now()  # Capture the entry time
                        slot_number = f"Slot {slot_index + 1}" 
                        self.slots[row][col]['text'] = f"Slot {slot_index + 1}\nOccupied"
                        self.slots[row][col]['bg'] = "#ffd89b"
                        unique_code = str(uuid.uuid4())[:8]
                        self.occupied_slots[slot_index] = (name, vehicle_number, vehicle_type, entry_time, unique_code)

                        if hasattr(self, 'success_label'):
                            self.success_label.destroy()
                        if hasattr(self, 'unique_code_label'):
                            self.unique_code_label.destroy()

                        self.success_label = tk.Label(self.vehicle_form_frame, text="Vehicle is added successfully", bg="black", fg="red", font=("Times New Roman", 20))
                        self.success_label.pack(pady=(10, 0))
                        
                        self.ticket_frame.grid() 
                        self.ticket_label.config(text=(
                        "           PARKING TICKET\n"
                        "------------------------------------------\n\n"
                        f"Owner's Name: {name}\n\n"
                        f"Vehicle Number: {vehicle_number}\n\n"
                        f"Slot Number: {slot_number}\n\n"
                        f"Entry Time: {entry_time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                        f"Unique Code: {unique_code}\n\n"
                        "------------------------------------------\n"
                      ))


                        self.name_entry.delete(0, tk.END)
                        self.vehicle_number_entry.delete(0, tk.END)
                        self.vehicle_type_combobox.set('')
                    else:
                          messagebox.showinfo("Information", "No empty slots available.")
                else:
                    messagebox.showinfo("Error", "Invalid vehicle number format.")
            else:
                messagebox.showinfo("Error", "Invalid state code. Please enter a valid Indian vehicle number.")
        else:
            messagebox.showinfo("Information", "Please fill all fields.")
                         
                    
                       
        
    def find_empty_slot(self):
        for i in range(100):
            if i not in self.occupied_slots:
                return i
        return None

    def show_parking_slots(self):
        # Hide the ticket frame if showing
        self.ticket_frame.grid_remove()
        for slot in self.slots:
            for label in slot:
                label.grid(row=self.slots.index(slot), column=slot.index(label), padx=5, pady=5)

    def manage_vehicle(self):
        self.hide_parking_slots() 
        if hasattr(self, 'vehicle_form_frame'):
            self.vehicle_form_frame.grid_forget()

        self.create_remove_vehicle_form()

    def create_remove_vehicle_form(self):
        self.right_frame.config(bg="black")
        self.remove_vehicle_frame = tk.Frame(self.right_frame, bg="black")
        self.remove_vehicle_frame.grid(row=0, column=0, sticky="nsew")

        # Left side input form
        input_frame = tk.Frame(self.remove_vehicle_frame, bg="black")
        input_frame.grid(row=0, column=0, sticky="nsw", padx=10, pady=10)

        tk.Label(input_frame, text="Enter your name:", bg="black", fg="white", font=("Helvetica", 20)).pack(anchor="w",padx = 40, pady=(50, 5))
        self.remove_name_entry = tk.Entry(input_frame, bg="black", fg="white", font=("Helvetica", 18), width=40, bd=3, highlightthickness=2, highlightbackground="white")
        self.remove_name_entry.pack(padx=40, pady=(10,30))

        tk.Label(input_frame, text="Enter your vehicle number:", bg="black", fg="white", font=("Helvetica", 20)).pack(anchor="w", padx = 40,pady=(20,5))
        self.remove_vehicle_number_entry = tk.Entry(input_frame, bg="black", fg="white", font=("Helvetica", 18), width=40, bd=3, highlightthickness=2, highlightbackground="white")
        self.remove_vehicle_number_entry.pack(padx=40, pady=(10,30))

        tk.Label(input_frame, text="Enter the security code:", bg="black", fg="white", font=("Helvetica", 20)).pack(anchor="w", padx = 40,pady = (20,5))
        self.remove_code_entry = tk.Entry(input_frame, bg="black", fg="white", font=("Helvetica", 18), width=40, bd=3, highlightthickness=2, highlightbackground="white")
        self.remove_code_entry.pack(padx=40, pady=(10,30))

        self.remove_button = tk.Button(input_frame, text="Retrieve Vehicle", bg="green",fg="white", command=self.remove_vehicle, font=("Helvetica", 16,'bold'), padx=20, pady=10)
        self.remove_button.pack(pady=20)

        # Right side for displaying the bill
        self.bill_frame = tk.Frame(self.remove_vehicle_frame, bg="black")
        self.bill_frame.grid(row=0, column=1, sticky="nse", padx=30, pady=60)

        self.bill_label= tk.Label(self.bill_frame, text="", bg="black", fg="white", font=("Helvetica", 16),anchor="w",justify=tk.LEFT)
        self.bill_label.pack(fill="both", expand=True)

        self.back_button.grid_forget()  # Add this line



    def remove_vehicle(self):
        remove_name = self.remove_name_entry.get().strip()
        remove_vehicle_number = self.remove_vehicle_number_entry.get().strip()
        remove_code = self.remove_code_entry.get().strip()

        if hasattr(self, 'success_message_label'):
            self.success_message_label.destroy()

        for slot_index, (name, vehicle_number, vehicle_type, entry_time, unique_code) in self.occupied_slots.items():
            if name == remove_name and vehicle_number == remove_vehicle_number and unique_code == remove_code:
                

                exit_time = datetime.now()  # Capture exit time
                parking_duration = (exit_time - entry_time).total_seconds() / 3600  # Duration in hours
                if parking_duration < 1:
                    parking_fee = 40  # Flat rate for less than 1 hour
                else:
                    parking_fee = self.rate_per_hour * parking_duration

                self.slots[slot_index // 10][slot_index % 10]['text'] = f"Slot {slot_index + 1}\nNone"
                self.slots[slot_index // 10][slot_index % 10]['bg'] = "#041B2D"
                del self.occupied_slots[slot_index]

                # Generate and display the parking bill
                self.bill_label.config(text =(
                "           BILL DETAILS\n"
                "------------------------------------------\n\n"
                f"Owner's Name: {name}\n\n"
                f"Vehicle Number: {vehicle_number}\n\n"
                f"Entry Time: {entry_time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                f"Exit Time: {exit_time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                f"Duration: {parking_duration:.2f} hours\n\n"
                f"Cost per Hour: Rs. {self.rate_per_hour}\n\n"
                f"Total Bill: Rs. {parking_fee:.2f}\n\n"
                 "------------------------------------------\n"
                ))
               # After showing the bill, display 'Removed Successfully'
                self.success_message_label = tk.Label(self.remove_vehicle_frame, text="Vehicle is retrieved successfully.", bg="black", fg="red", font=("Times New Roman", 20))
                self.success_message_label.grid(row=1, column=0, columnspan=2, pady=(10, 0))  # Placing the success message below the form

                

                return

        messagebox.showinfo("Error", "Vehicle details or unique code do not match.")


if __name__ == "__main__":
    root = tk.Tk()
    app = ParkingLotApp(root)
    root.mainloop()
