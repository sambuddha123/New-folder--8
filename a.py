import tkinter as tk
from tkinter import messagebox,ttk

class RestaurantApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management System")
        self.root.geometry("800x600")

        self.menu_items = {
            "Burger": 5.99,
            "Pizza": 8.99,
            "Pasta": 7.99,
            "Salad": 4.99,
            "Soda": 1.99
        }

        self.exchange_rate =82

        self.setup_background(root)

        frame=ttk.Frame(root, bg="white")
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        ttk.Label(frame, text="Restaurant Management System", font=("Helvetica", 20), bg="white").grid(row=0, columnspan=2, pady=10)

        self.menu_labels={}
        self.menu_qty={}

        for i,(item,price) in enumerate(self.menu_items.items(), start=1):
            label=ttk.Label(frame, text=f"{item} - ${price:.2f}", font=("Helvetica", 14), bg="white")
            label.grid(row=i, column=0, padx=10, pady=5, sticky=tk.W)
            self.menu_labels[item]=label

            qut_entry=ttk.Entry(frame, width=5)
            qut_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_qty[item]=qut_entry

            self.currency_var=tk.StringVar()
            ttk.Label(frame,text="currency",font=("Helvetica",14),bg="white").grid(row=i,column=2,padx=10,pady=5)

            currency_dropdown=ttk.Combobox(frame,textvariable=self.currency_var,values=["USD","INR"],state="readonly",width=10)
            currency_dropdown.grid(row=i,column=3,padx=10,pady=5)
            currency_dropdown.current(0)

            self.currency_var.trace("w",self.update_price_label)

            order_button=ttk.Button(frame,text="Place Order",command=self.place_order)
            order_button.grid(row=len(self.menu_items)+1,columnspan=2,pady=20)
            
    def setup_background(self, root):
        bg_width, bg_height = 800, 600
        canvas = tk.Canvas(root, width=bg_width, height=bg_height)
        canvas.pack()
        background_image = tk.PhotoImage(file="background.png")
        original_width = background_image.width()
        original_height = background_image.height()
        canvas.create_image(0, 0, anchor=tk.NW, image=background_image)
        canvas.image = background_image

    def update_menu_prices(self, *args):
        currency = self.currency_var.get()
        symbol="₹" if currency=="INR" else "$"
        rate=1 if currency=="INR" else self.exchange_rate

        for item,entry in self.menu_qty.items():
            quantity=entry.get()
            quantity=int(quantity)
            price=self.menu_items[item]*quantity*rate
            cost=quantity*price
            total_cost+=cost

            if quantity>0:
                order_summary+=f"{item} : {quantity} x {symbol}{cost:.2f}={symbol}{price:.2f}\n"
                massagebox.showinfo("Order Summary",f"Your order:\n{order_summary}\nTotal: {symbol}{total_cost:.2f}")
            else:
                messagebox.showwarning("No Items Selected","Please select at least one item to place an order.")

            if __name__=="__main__":
                root=tk.Tk()
                app=RestaurantApp(root)
                root.mainloop()
