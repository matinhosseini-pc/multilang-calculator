import customtkinter as ctk
from math import *
import tkinter.messagebox as msgbox

# ---------- دیکشنری ترجمه ----------
texts = {
    "en": {
        "title": "Multi-Language Calculator",
        "history": "History",
        "show_history": "Show History",
        "lang": "Language",
        "error": "Error",
        "clear_history": "Clear History"
    },
    "fa": {
        "title": "ماشین حساب چند زبانه",
        "history": "تاریخچه",
        "show_history": "نمایش تاریخچه",
        "lang": "زبان",
        "error": "خطا",
        "clear_history": "پاک کردن تاریخچه"
    },
    "ar": {
        "title": "آلة حاسبة متعددة اللغات",
        "history": "السجل",
        "show_history": "إظهار السجل",
        "lang": "اللغة",
        "error": "خطأ",
        "clear_history": "مسح السجل"
    },
    "tr": {
        "title": "Çok Dilli Hesap Makinesi",
        "history": "Geçmiş",
        "show_history": "Geçmişi Göster",
        "lang": "Dil",
        "error": "Hata",
        "clear_history": "Geçmişi Temizle"
    }
}

class Calculator:
    def __init__(self):
        self.current_lang = "en"  # زبان پیش‌فرض
        self.show_history_flag = False

        # پنجره اصلی
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        self.root = ctk.CTk()
        self.update_title()
        self.root.geometry("420x600")
        self.root.resizable(False, False)

        self.current_input = ""
        self.history = []
        self.HISTORY_MAX = 10

        self.display_var = ctk.StringVar()
        self.display_var.set("0")

        self.create_widgets()
        self.update_language()

    def update_title(self):
        self.root.title(texts[self.current_lang]["title"])

    def create_widgets(self):
        # نمایشگر
        self.display = ctk.CTkEntry(self.root, textvariable=self.display_var, font=("Arial", 32), justify="right",
                                    state="readonly", height=70)
        self.display.pack(padx=10, pady=(10, 5), fill="x")

        # فریم بالایی (تاریخچه + زبان)
        top_frame = ctk.CTkFrame(self.root)
        top_frame.pack(padx=10, pady=5, fill="x")

        self.history_check = ctk.CTkCheckBox(top_frame, text=texts[self.current_lang]["show_history"],
                                            command=self.toggle_history)
        self.history_check.pack(side="left", padx=5)

        self.lang_label = ctk.CTkLabel(top_frame, text=texts[self.current_lang]["lang"])
        self.lang_label.pack(side="left", padx=(20, 5))

        self.lang_var = ctk.StringVar(value="en")
        self.lang_menu = ctk.CTkOptionMenu(top_frame, values=["en", "fa", "ar", "tr"],
                                          variable=self.lang_var, command=self.change_language)
        self.lang_menu.pack(side="left", padx=5)

        # تاریخچه (ابتدا مخفی)
        self.history_frame = ctk.CTkFrame(self.root)
        self.history_label = ctk.CTkLabel(self.history_frame, text=texts[self.current_lang]["history"], font=("Arial", 14))
        self.history_label.pack(anchor="w")
        self.history_text = ctk.CTkTextbox(self.history_frame, height=100, font=("Arial", 12))
        self.history_text.pack(fill="x", pady=5, padx=5)

        self.clear_history_btn = ctk.CTkButton(self.history_frame, text=texts[self.current_lang]["clear_history"],
                                             command=self.clear_history, fg_color="#F44336", hover_color="#D32F2F")
        self.clear_history_btn.pack(pady=5)

        # دکمه‌های اصلی
        self.buttons_frame = ctk.CTkFrame(self.root)
        self.buttons_frame.pack(pady=10, fill="both", expand=True)

        main_buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['±', '0', '.', '=']
        ]

        for i, row in enumerate(main_buttons):
            for j, btn_text in enumerate(row):
                if btn_text == '=':
                    btn = ctk.CTkButton(self.buttons_frame, text=btn_text, command=self.evaluate, font=("Arial", 18),
                                        fg_color="#4CAF50", hover_color="#45A049", corner_radius=35)
                elif btn_text == 'C':
                    btn = ctk.CTkButton(self.buttons_frame, text=btn_text, command=self.clear, font=("Arial", 18),
                                        fg_color="#F44336", hover_color="#D32F2F", corner_radius=35)
                elif btn_text == '⌫':
                    btn = ctk.CTkButton(self.buttons_frame, text=btn_text, command=self.backspace, font=("Arial", 18), corner_radius=35)
                elif btn_text == '±':
                    btn = ctk.CTkButton(self.buttons_frame, text=btn_text, command=self.plus_minus, font=("Arial", 18), corner_radius=35)
                else:
                    btn = ctk.CTkButton(self.buttons_frame, text=btn_text, command=lambda t=btn_text: self.add_to_display(t),
                                        font=("Arial", 18), corner_radius=35)
                btn.grid(row=i, column=j, padx=5, pady=5, sticky="nsew")

        for i in range(5):
            self.buttons_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.buttons_frame.grid_columnconfigure(j, weight=1)

    # -------------------------------------------------
    def update_language(self):
        # به‌روزرسانی متن همه ویجت‌ها
        self.update_title()
        self.history_check.configure(text=texts[self.current_lang]["show_history"])
        self.lang_label.configure(text=texts[self.current_lang]["lang"])
        self.history_label.configure(text=texts[self.current_lang]["history"])
        self.clear_history_btn.configure(text=texts[self.current_lang]["clear_history"])
        if self.show_history_flag:
            self.update_history_display()

    def change_language(self, choice):
        self.current_lang = choice
        self.update_language()

    def toggle_history(self):
        self.show_history_flag = self.history_check.get()
        if self.show_history_flag:
            self.history_frame.pack(padx=10, pady=5, fill="x")
            self.update_history_display()
            self.root.geometry("420x750")
        else:
            self.history_frame.pack_forget()
            self.root.geometry("420x600")

    def update_history_display(self):
        self.history_text.delete("1.0", ctk.END)
        for entry in self.history[-self.HISTORY_MAX:]:
            self.history_text.insert(ctk.END, entry + "\n")
        self.history_text.see(ctk.END)

    def add_to_history(self, entry):
        self.history.append(entry)
        if len(self.history) > self.HISTORY_MAX:
            self.history.pop(0)
        if self.show_history_flag:
            self.update_history_display()

    def clear_history(self):
        self.history.clear()
        if self.show_history_flag:
            self.update_history_display()

    def add_to_display(self, value):
        self.current_input += str(value)
        self.update_display()

    def update_display(self):
        self.display_var.set(self.current_input if self.current_input else "0")

    def clear(self):
        self.current_input = ""
        self.update_display()

    def backspace(self):
        self.current_input = self.current_input[:-1]
        self.update_display()

    def plus_minus(self):
        if self.current_input and self.current_input[0] == '-':
            self.current_input = self.current_input[1:]
        else:
            self.current_input = '-' + self.current_input
        self.update_display()

    def evaluate(self):
        try:
            result = eval(self.current_input)
            expr = f"{self.current_input} = {result}"
            self.add_to_history(expr)
            self.current_input = str(result)
            self.update_display()
        except:
            self.current_input = texts[self.current_lang]["error"]
            self.update_display()
            self.current_input = ""

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = Calculator()
    app.run()