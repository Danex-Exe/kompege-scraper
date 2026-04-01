import tkinter as tk
from tkinter import ttk, scrolledtext

# from scraper.client import KompegeClient
# from pdf_generator.render import generate_pdf


class KompegeApp:
    def __init__(self, root: tk.Tk):
        self.variants: list[dict] = []

        self.root = root
        self.root.title("Kompege Scraper")
        self.root.geometry("600x500+400+200")
        self.root.resizable(False, False)
        # self.client = KompegeClient()

        self.form = ttk.Frame(root)
        self.form.pack(pady=10, padx=10, fill=tk.X)

        ttk.Label(self.form, text="Количество вариантов:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)

        self.variant_count = ttk.Entry(self.form, width=2, validate='key', validatecommand=(self.root.register(self.validate_input), '%P'))
        self.variant_count.grid(row=0, column=1, padx=5, pady=5, sticky=tk.W)
        self.variant_count.insert(0, "1")

        self.form_button = ttk.Button(self.form, text="Получить вариант(-ы)", command=self.generate_variant)
        self.form_button.grid(row=0, column=2, columnspan=2, pady=10, padx=35)

        ttk.Label(root, text="Лог:").pack()
        self.log = scrolledtext.ScrolledText(root, width=70, height=20, state=tk.DISABLED)
        self.log.pack(pady=5)

        self.log.tag_config("info", foreground="black")
        self.log.tag_config("error", foreground="red")
        self.log.tag_config("success", foreground="green")


    def log_message(self, message: str, tag: str = "info"):
        self.log.config(state=tk.NORMAL)
        self.log.insert(tk.END, message + "\n", tag)
        self.log.see(tk.END)
        self.log.config(state=tk.DISABLED)
        self.root.update()

    
    def validate_input(self, new_value: str):
        if new_value == "":
            return True
        return new_value.isdigit() and len(new_value) <= 2


    def generate_variant(self):
        self.clear_log()

        variant_count = self.variant_count.get()

        try:
            variant_count = int(variant_count)

        except:
            self.log_message("Укажите корректное число вариантов!", "error")
            return

        self.form_button.config(state=tk.DISABLED)

        self.log_message(f"Получение {variant_count} варинт{'а' if variant_count == 1 else 'ов'}")
        
        for i in range(variant_count):
            n = i+1

            self.log_message(f"- Получение варианта №{n}")
            
            try:
                self.log_message(f"- Успех")

                self.variants += [{}]

            except:
                self.log_message(f"- Произошла ошибка при получении варианта №{n}")

                self.variants += [None]

        if (neg_count := self.variants.count(None)) == 0:
            if variant_count == 1:
                data = ('', '', '1', '')
            elif variant_count <= 4:
                data = ('и', 'ы', str(variant_count), 'а')
            else:
                data = ('и', 'ы', str(variant_count), 'ов')

            text = 'Был%s получен%s %s вариант%s' % data

            self.log_message(text, "success")

            word = "Вариант"
            if variant_count < 5 and variant_count != 1: word += 'а'
            elif variant_count != 1: word += 'ы'

            self.button_save_pdf = ttk.Button(root, text=f"Скачать {variant_count} {word} в формате PDF", command=self.save_pdf)
            self.button_save_pdf.pack()

        else:
            if variant_count-neg_count == 1:
                data = ('', '', '1', '')
            elif variant_count-neg_count <= 4:
                data = ('и', 'ы', str(variant_count), 'а')
            elif variant_count-neg_count > 4:
                data = ('и', 'ы', str(variant_count), 'ов')
            
            if variant_count != neg_count:
                text = 'Был%s получен%s %s вариант%s' % data

                self.log_message(text, "success")

                if neg_count == 1:
                    data = ('', '', '1', '')
                elif neg_count <= 4:
                    data = ('и', 'ы', str(variant_count), 'а')
                elif neg_count > 4:
                    data = ('и', 'ы', str(variant_count), 'ов')

                text = 'Не был%s получен%s %s вариант%s' % data

                self.log_message(text, 'error')

                ttk.Button(root, text="Повторить попытку", command=...).pack()

            else:
                self.log_message("Не было получено ни одного варианта", "error")


    def save_pdf(self):
        self.clear_log()

        self.button_save_pdf.config(state=tk.DISABLED)
        
        self.log_message("Генерация PDF...")


    def clear_log(self):
        self.log.config(state=tk.NORMAL)
        self.log.delete(1.0, tk.END)
        self.log.config(state=tk.DISABLED)


if __name__ == "__main__":
    root = tk.Tk()
    app = KompegeApp(root)
    root.mainloop()

"""
root.protocol("WM_DELETE_WINDOW", finish)

def finish():
    root.destroy()
    print("Закрытие приложения")
"""
"""
button["stale"] = ["disabled"]
"""