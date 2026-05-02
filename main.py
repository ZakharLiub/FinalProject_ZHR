import tkinter as tk
from googlesearch import search

def get_direct_site(event):
    query = entry.get().strip()

    if query:
        print(f"Аналізую запит: '{query}'...")
        try:
            for url in search(query, num_results=1):
                print(f"Знайдено прямий сайт: {url}")
                break
        except Exception as e:
            print(f"Сталася помилка: {e}")


root = tk.Tk()
root.title("Прямий перехід")
root.geometry("300x120")

tk.Label(root, text="Введіть слово (напр. папуга):").pack(pady=10)

entry = tk.Entry(root, width=35)
entry.pack(pady=5)
entry.focus_set()

entry.bind('<Return>', get_direct_site)

root.mainloop()
