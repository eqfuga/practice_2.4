import tkinter as tk
import requests
from PIL import Image, ImageTk
from io import BytesIO

def get_cat():
    get_animal("https://api.thecatapi.com/v1/images/search", "Кот")

def get_dog():
    get_animal("https://api.thedogapi.com/v1/images/search", "Собака")

def get_animal(api_url, animal_type):
    try:
        response = requests.get(api_url)
        data = response.json()
        
        image_url = data[0]['url']

        img_response = requests.get(image_url)
        img = Image.open(BytesIO(img_response.content))

        img.thumbnail((500, 400))

        photo = ImageTk.PhotoImage(img)
        label.config(image=photo)
        label.image = photo

        info_label.config(text=f"Случайное фото {animal_type}")
        
    except:
        info_label.config(text="Ошибка загрузки")

root = tk.Tk()
root.title("Фото животных")
root.geometry("600x600")

label = tk.Label(root)
label.pack(pady=20)

info_label = tk.Label(root, text="Нажми кнопку", font=("Arial", 12))
info_label.pack()

btn_frame = tk.Frame(root)
btn_frame.pack(pady=20)

btn_cat = tk.Button(btn_frame, text="Получить кота", command=get_cat, 
                    bg="lightblue", font=("Arial", 12), padx=20, pady=5)
btn_cat.pack(side="left", padx=10)

btn_dog = tk.Button(btn_frame, text="Получить собаку", command=get_dog, 
                    bg="lightgreen", font=("Arial", 12), padx=20, pady=5)
btn_dog.pack(side="left", padx=10)

root.mainloop()