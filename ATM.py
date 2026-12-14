import tkinter as tk
from tkinter import messagebox, simpledialog

users = {
    "1001": {"name": "Yash", "pin": "1234", "bal": 10000, "history": []}
}

root = tk.Tk()
root.title("House ATM")
root.geometry("460x560")
root.resizable(True, True)
acc = ""
tries = 0

def clear():
    for w in root.winfo_children():
        w.destroy()

def start_page():
    clear()
    tk.Label(root, text="House ATM", font=("Arial", 20, "bold")).pack(pady=40)
    tk.Label(root, text="Welcome! Please Insert Your Card\n(Swagat hai! Apna Card Daalo)", font=("Arial", 12)).pack(pady=20)
    
    def insert_card():
        messagebox.showinfo("Card Inserted", "Card Inserted Successfully!\n(Card lag gaya bhai, ab Account No aur PIN daalo)")
        login_page()

    tk.Button(root, text="Insert Your Card (Card Daalo)", width=32, font=("Arial", 11, "bold"), command=insert_card).pack(pady=25, ipady=6)

def login_page():
    global tries
    tries = 0
    clear()
    
    tk.Label(root, text="House ATM", font=("Arial", 18, "bold")).pack(pady=15)
    tk.Label(root, text="Card Detected - Enter Details (Card Lag Gaya)", font=("Arial", 10, "bold"), fg="green").pack(pady=5)
    
    tk.Label(root, text="Enter Account Number (Account Number Daalo):", font=("Arial", 10)).pack(pady=(10, 0))
    e_acc = tk.Entry(root, width=28, font=("Arial", 11))
    e_acc.pack(pady=6, ipady=3)
    
    tk.Label(root, text="4-Digit PIN:", font=("Arial", 10)).pack()
    e_pin = tk.Entry(root, show="*", width=28, font=("Arial", 11))
    e_pin.pack(pady=6, ipady=3)

    def check():
        global acc, tries
        a = e_acc.get()
        p = e_pin.get()
        if a in users and users[a]["pin"] == p:
            acc = a
            menu_page()
        else:
            tries += 1
            if tries == 3:
                messagebox.showerror("Block", "3 wrong attempts, card is blocked (3 baar galat PIN! Card block ho gaya bhai.)")
                root.destroy()
            else:
                messagebox.showwarning("Wrong (Galat)", f"PIN is wrong! (PIN galat hai!) {3-tries} tries left (chance bache hain.)")

    tk.Button(root, text="Proceed (Aage Badho)", width=32, font=("Arial", 10, "bold"), command=check).pack(pady=12, ipady=4)
    tk.Button(root, text="Open New Account (Naya Khata Kholo)", width=32, font=("Arial", 10, "bold"), command=new_acc_page).pack(pady=5, ipady=4)
    tk.Button(root, text="Cancel / Eject Card (Card Nikalo)", width=32, font=("Arial", 10), command=start_page).pack(pady=5, ipady=3)
    tk.Label(root, text="Test -> Acc: 1001 | PIN: 1234", fg="gray", font=("Arial", 10)).pack(pady=15)

def new_acc_page():
    clear()
    tk.Label(root, text="New Account (Naya Khata)", font=("Arial", 16, "bold")).pack(pady=18)
    
    tk.Label(root, text="Account No:", font=("Arial", 10)).pack()
    e1 = tk.Entry(root, width=28, font=("Arial", 11))
    e1.pack(pady=5, ipady=3)
    
    tk.Label(root, text="Your Name (Apna Naam):", font=("Arial", 10)).pack()
    e2 = tk.Entry(root, width=28, font=("Arial", 11))
    e2.pack(pady=5, ipady=3)
    
    tk.Label(root, text="4-Digit PIN:", font=("Arial", 10)).pack()
    e3 = tk.Entry(root, width=28, font=("Arial", 11))
    e3.pack(pady=5, ipady=3)

    def banao():
        a, n, p = e1.get(), e2.get(), e3.get()
        if a and n and len(p) == 4 and a not in users:
            users[a] = {"name": n, "pin": p, "bal": 1000, "history": ["Bonus: Rs.1000"]}
            messagebox.showinfo("Congratulations (Badhai Ho)", "Account opened! Received Rs.1000 bonus! (Khata khul gaya! Rs.1000 bonus mile hain.)")
            login_page()
        else:
            messagebox.showerror("Error", "Fill the details correctly! (Details sahi se bharo bhai.)")

    tk.Button(root, text="Create Account (Account Banao)", width=32, font=("Arial", 10, "bold"), command=banao).pack(pady=14, ipady=4)
    tk.Button(root, text="Go Back (Peeche Jao)", width=32, font=("Arial", 10, "bold"), command=login_page).pack(ipady=4)

def menu_page():
    clear()
    u = users[acc]
    tk.Label(root, text=f"Radhe Radhe, {u['name']}!", font=("Arial", 16, "bold")).pack(pady=16)
    lbl_bal = tk.Label(root, text=f"Available Balance (Khate Mein Paise): Rs. {u['bal']}", font=("Arial", 11, "bold"))
    lbl_bal.pack(pady=8)

    def nikalna():
        amt = simpledialog.askinteger("Withdraw Money (Paise Nikalo)", "Enter Amount (Kitne paise chahiye?)")
        if amt and amt > 0:
            if amt <= u["bal"]:
                u["bal"] -= amt
                u["history"].append(f"Withdrawal (Nikale): Rs.{amt}")
                lbl_bal.config(text=f"Available Balance (Khate Mein Paise): Rs. {u['bal']}")
                messagebox.showinfo("Done", "Collect your cash, please count it (Cash le lo bhai, ginti kar lena!)")
            else:
                messagebox.showerror("Pauper (Kangaal)", "You don't have enough money in your account! (Itne paise nahi hain account mein!)")

    def jma():
        amt = simpledialog.askinteger("Deposit Money (Paise Jma)", "Enter Amount (Kitne paise jma karne hain?)")
        if amt and amt > 0:
            u["bal"] += amt
            u["history"].append(f"Deposit (Paise Jma): Rs.{amt}")
            lbl_bal.config(text=f"Available Balance (Khate Mein Paise): Rs. {u['bal']}")
            messagebox.showinfo("Done", "Money deposited successfully! (Paise jma ho gaye!)")

    def hisab():
        h = "\n".join(u["history"][-5:]) or "There are no recent transactions (Abhi koi len-den nahi hua.)"
        messagebox.showinfo("Transaction History (Pichla Hisab)", h)

    def pin_badlo():
        p = simpledialog.askstring("PIN Change", "Enter New 4-digit PIN (4-digits ka Naya PIN daalo):", show="*")
        if p and len(p) == 4 and p.isdigit():
            u["pin"] = p
            messagebox.showinfo("Done", "New PIN set successfully! (Naya PIN set ho gaya!)")

    def collect_card():
        messagebox.showinfo("Card Ejected", "Please collect your card! (Apna card nikal lo bhai!)")
        start_page()

    btns = [
        ("Withdraw Money (Paise Nikalo)", nikalna),
        ("Deposit Money (Paise Jma)", jma),
        ("Transaction History (Pichla Hisab)", hisab),
        ("Change PIN (PIN Badlo)", pin_badlo),
        ("Collect Your Card (Card Nikalo)", collect_card)
    ]
    for text, fn in btns:
        tk.Button(root, text=text, width=32, font=("Arial", 10, "bold"), command=fn).pack(pady=6, ipady=4)

start_page()
root.mainloop()
