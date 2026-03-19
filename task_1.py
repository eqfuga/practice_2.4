import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Погода")
        self.root.geometry("400x500")

        self.api_key = "ccdeaec1baaeddf2505bf3b0c06f90de"

        tk.Label(root, text="Погодное приложение", 
                font=("Arial", 18, "bold")).pack(pady=10)
        
        self.city_entry = tk.Entry(root, width=30, font=("Arial", 12))
        self.city_entry.pack(pady=10)
        self.city_entry.insert(0, "Москва")
        
        tk.Button(root, text="Узнать погоду", command=self.get_weather,
                 bg="#4CAF50", fg="white", font=("Arial", 12)).pack(pady=10)
        
        self.weather_frame = tk.Frame(root, relief="solid", bd=1)
        self.weather_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        self.icon_label = tk.Label(self.weather_frame)
        self.icon_label.pack(pady=10)
        
        self.city_label = tk.Label(self.weather_frame, font=("Arial", 16, "bold"))
        self.city_label.pack()
        
        self.temp_label = tk.Label(self.weather_frame, font=("Arial", 24, "bold"))
        self.temp_label.pack()
        
        self.desc_label = tk.Label(self.weather_frame, font=("Arial", 12))
        self.desc_label.pack()
        
        self.details_label = tk.Label(self.weather_frame, font=("Arial", 10), justify="left")
        self.details_label.pack(pady=10)
    
    def get_weather(self):
        city = self.city_entry.get()
        
        try:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric&lang=ru"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                self.city_label.config(text=f"{data['name']}, {data['sys']['country']}")
                self.temp_label.config(text=f"{round(data['main']['temp'])}°C")
                self.desc_label.config(text=data['weather'][0]['description'].capitalize())
                
                details = f"Ощущается как: {round(data['main']['feels_like'])}°C\n"
                details += f"Влажность: {data['main']['humidity']}%\n"
                details += f"Ветер: {data['wind']['speed']} м/с"
                self.details_label.config(text=details)
                
                icon_code = data['weather'][0]['icon']
                icon_url = f"https://openweathermap.org/img/wn/{icon_code}.png"
                icon_response = requests.get(icon_url)
                
                if icon_response.status_code == 200:
                    img = Image.open(BytesIO(icon_response.content))
                    img = img.resize((80, 80))
                    photo = ImageTk.PhotoImage(img)
                    self.icon_label.config(image=photo)
                    self.icon_label.image = photo
            else:
                messagebox.showerror("Ошибка", "Город не найден")
                
        except requests.exceptions.ConnectionError:
            messagebox.showerror("Ошибка", "Нет подключения к интернету")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Что-то пошло не так: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()