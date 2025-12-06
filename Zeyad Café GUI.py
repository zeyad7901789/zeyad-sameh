# File: cafe_gui.py
# Zeyad Café GUI using Tkinter
# 1) Main Window (Order)
# 2) Customer Data Window
# 3) Order Confirmation Window

import tkinter as tk
import webbrowser  # لفتح المتصفح من زر

# ---------------------------
# 1) إنشاء نافذة البرنامج الأساسية (Main Window)
# ---------------------------
root = tk.Tk()  # To display the interface (main window)
root.title("Zeyad Café - Main Window")
root.geometry("600x450")      # Control interface measurements (Width x Height)
root.resizable(False, False)  # منع تغيير الحجم

# تنظيم الأعمدة
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.columnconfigure(2, weight=1)

# ---------------------------
# 2) عنوان الكافيه
# ---------------------------
title_label = tk.Label(
    root,
    text="Welcome to Zeyad Café",
    font=("Arial", 18, "bold")
)
title_label.grid(row=0, column=0, columnspan=3, pady=20, sticky="n")

# ---------------------------
# 3) قائمة الأسعار (Menu)
# ---------------------------
menu_label = tk.Label(root, text="Menu (Price per item)", font=("Arial", 12, "bold"))
menu_label.grid(row=1, column=0, columnspan=3, pady=(0, 10))

item1_label = tk.Label(root, text="Coffee (25 EGP)")
item2_label = tk.Label(root, text="Tea   (15 EGP)")
item3_label = tk.Label(root, text="Cake  (30 EGP)")

item1_label.grid(row=2, column=0, padx=10, pady=5, sticky="w")
item2_label.grid(row=3, column=0, padx=10, pady=5, sticky="w")
item3_label.grid(row=4, column=0, padx=10, pady=5, sticky="w")

# ---------------------------
# 4) حقول إدخال الكميات (Entry)
# ---------------------------
qty1_label = tk.Label(root, text="Quantity:")
qty2_label = tk.Label(root, text="Quantity:")
qty3_label = tk.Label(root, text="Quantity:")

qty1_label.grid(row=2, column=1, padx=5, sticky="e")
qty2_label.grid(row=3, column=1, padx=5, sticky="e")
qty3_label.grid(row=4, column=1, padx=5, sticky="e")

entry_coffee = tk.Entry(root, width=10)
entry_tea = tk.Entry(root, width=10)
entry_cake = tk.Entry(root, width=10)

entry_coffee.grid(row=2, column=2, padx=5, sticky="w")
entry_tea.grid(row=3, column=2, padx=5, sticky="w")
entry_cake.grid(row=4, column=2, padx=5, sticky="w")

# ---------------------------
# 5) دالة حساب الإجمالي (Function inside button)
# ---------------------------
def calculate_total():
    """حساب إجمالي الطلب وعرضه في Label بالأسفل"""
    try:
        coffee_qty = int(entry_coffee.get() or 0)
        tea_qty = int(entry_tea.get() or 0)
        cake_qty = int(entry_cake.get() or 0)
    except ValueError:
        result_label.config(text="Please enter numbers only in quantities!")
        return

    coffee_price = 25
    tea_price = 15
    cake_price = 30

    total = (coffee_qty * coffee_price) + (tea_qty * tea_price) + (cake_qty * cake_price)
    result_label.config(text=f"Total Order = {total} EGP")

# ---------------------------
# 6) دالة لمسح البيانات (Clear)
# ---------------------------
def clear_form():
    """مسح كل الكميات والنتيجة"""
    entry_coffee.delete(0, tk.END)
    entry_tea.delete(0, tk.END)
    entry_cake.delete(0, tk.END)
    result_label.config(text="Total Order = 0 EGP")

# ---------------------------
# 7) دالة زر الموقع (فتح صفحة الكافيه في المتصفح)
# ---------------------------
def open_website():
    """فتح المتصفح على رابط معين"""
    url = "https://www.google.com"  # ممكن تغييره لرابط الكافيه
    webbrowser.open(url)

# ---------------------------
# 8) دالة النافذة الثالثة: تأكيد الطلب (Order Confirmation)
# ---------------------------
def open_confirmation_window(summary_text):
    """
    نافذة تأكيد الطلب:
    تستقبل نص ملخص (summary_text)
    وتعرضه في نافذة جديدة (Toplevel)
    """
    if summary_text.strip() == "":
        return

    confirm_window = tk.Toplevel(root)
    confirm_window.title("Zeyad Café - Order Confirmation")
    confirm_window.geometry("400x300")
    confirm_window.resizable(False, False)

    header_label = tk.Label(
        confirm_window,
        text="Order Confirmation - Zeyad Café",
        font=("Arial", 14, "bold")
    )
    header_label.pack(pady=15)

    summary_label_confirm = tk.Label(
        confirm_window,
        text=summary_text,
        justify="left"
    )
    summary_label_confirm.pack(pady=10)

    close_btn = tk.Button(
        confirm_window,
        text="Close",
        command=confirm_window.destroy,
        width=10
    )
    close_btn.pack(pady=10)

# ---------------------------
# 9) دالة النافذة الثانية: إدخال بيانات العميل + ربطها بالطلب
# ---------------------------
def open_customer_window():
    """
    نافذة بيانات العميل:
    تربط بيانات العميل مع إجمالي الطلب وتقوم بفتح نافذة التأكيد
    """
    customer_window = tk.Toplevel(root)
    customer_window.title("Zeyad Café - Customer Data")
    customer_window.geometry("420x340")
    customer_window.resizable(False, False)

    for i in range(3):
        customer_window.columnconfigure(i, weight=1)

    header_label = tk.Label(
        customer_window,
        text="Customer Information",
        font=("Arial", 14, "bold")
    )
    header_label.grid(row=0, column=0, columnspan=3, pady=15)

    name_label = tk.Label(customer_window, text="Name:")
    name_label.grid(row=1, column=0, padx=5, pady=5, sticky="e")
    name_entry = tk.Entry(customer_window, width=25)
    name_entry.grid(row=1, column=1, columnspan=2, padx=5, pady=5, sticky="w")

    phone_label = tk.Label(customer_window, text="Phone:")
    phone_label.grid(row=2, column=0, padx=5, pady=5, sticky="e")
    phone_entry = tk.Entry(customer_window, width=25)
    phone_entry.grid(row=2, column=1, columnspan=2, padx=5, pady=5, sticky="w")

    table_label = tk.Label(customer_window, text="Table No:")
    table_label.grid(row=3, column=0, padx=5, pady=5, sticky="e")
    table_entry = tk.Entry(customer_window, width=10)
    table_entry.grid(row=3, column=1, padx=5, pady=5, sticky="w")

    message_label = tk.Label(customer_window, text="", fg="red", font=("Arial", 10, "bold"))
    message_label.grid(row=4, column=0, columnspan=3, pady=5)

    summary_label = tk.Label(
        customer_window,
        text="",
        fg="blue",
        font=("Arial", 10, "bold"),
        justify="left"
    )
    summary_label.grid(row=6, column=0, columnspan=3, pady=10)

    def save_and_link_order():
        name = name_entry.get().strip()
        phone = phone_entry.get().strip()
        table_no = table_entry.get().strip()

        if name == "" or phone == "" or table_no == "":
            message_label.config(text="Please fill all fields!", fg="red")
            summary_label.config(text="")
            return

        calculate_total()

        order_text = result_label.cget("text")

        full_summary = f"Customer: {name}\nPhone: {phone}\nTable: {table_no}\n{order_text}"

        summary_label.config(text=full_summary)
        message_label.config(text="Customer data linked with order.", fg="green")

    def open_confirmation_from_customer():
        current_summary = summary_label.cget("text")
        if current_summary.strip() == "":
            message_label.config(text="Please save and link order first!", fg="red")
        else:
            open_confirmation_window(current_summary)

    save_button = tk.Button(
        customer_window,
        text="Save & Link Order",
        command=save_and_link_order,
        width=18
    )
    save_button.grid(row=5, column=0, columnspan=3, pady=5)

    confirm_button = tk.Button(
        customer_window,
        text="Confirm Order",
        command=open_confirmation_from_customer,
        width=18
    )
    confirm_button.grid(row=7, column=0, columnspan=3, pady=5)

    close_button = tk.Button(
        customer_window,
        text="Close",
        command=customer_window.destroy,
        width=10
    )
    close_button.grid(row=8, column=0, columnspan=3, pady=5)

# ---------------------------
# 10) الأزرار في النافذة الرئيسية (Main Window Buttons)
# ---------------------------
calc_button = tk.Button(
    root,
    text="Calculate Total",
    command=calculate_total,
    width=15
)
calc_button.grid(row=5, column=0, pady=20)

clear_button = tk.Button(
    root,
    text="Clear",
    command=clear_form,
    width=15
)
clear_button.grid(row=5, column=1, pady=20)

website_button = tk.Button(
    root,
    text="Open Café Website",
    command=open_website,
    width=15
)
website_button.grid(row=5, column=2, pady=20)

customer_button = tk.Button(
    root,
    text="Customer Data",
    command=open_customer_window,
    width=15
)
customer_button.grid(row=7, column=0, columnspan=3, pady=10)

# ---------------------------
# 11) Label لعرض النتيجة
# ---------------------------
result_label = tk.Label(
    root,
    text="Total Order = 0 EGP",
    font=("Arial", 12, "bold"),
    fg="green"
)
result_label.grid(row=6, column=0, columnspan=3, pady=10)

# ---------------------------
# 12) تشغيل لوب الواجهة (mainloop)
# ---------------------------
root.mainloop()
