import tkinter as tk
from tkinter import messagebox
import requests

PINNED_CERT = 'valid_cert.pem'
SERVER_URL = 'https://127.0.0.1:8443/stocks-data.json'

def fetch_data():
    try:
        response = requests.get(SERVER_URL, verify=PINNED_CERT)
        response.raise_for_status()
        data = response.json()
        
        weather = data.get('current_weather', {})
        temp = weather.get('temperature', 'N/A')
        wind = weather.get('windspeed', 'N/A')
        
        result_label.config(
            text=f"Температура: {temp}°C\nСкорость ветра: {wind} км/ч\n\nПодлинность сервера подтверждена!", 
            fg="green"
        )
    
    except requests.exceptions.SSLError:
        messagebox.showerror(
            "Server validation error", 
            "ОШИБКА!\n\nСертификат сервера не совпадает с зашитым в приложение (SSL Pinning Failed)."
        )
        result_label.config(text="Ошибка валидации сервера", fg="red")
    except Exception as e:
        messagebox.showerror("Network Error", f"Не удалось подключиться к серверу:\n{e}")

root = tk.Tk()
root.title("Secure Weather App (SSL Pinning)")
root.geometry("400x250")

title_label = tk.Label(root, text="Текущая погода (Москва)", font=("Verdana", 13, "normal"))
title_label.pack(pady=10)

fetch_button = tk.Button(root, text="Скачать данные по HTTPS", command=fetch_data, bg="#710277", fg="white", font=("Verdana", 11, "normal"))
fetch_button.pack(pady=10)

result_label = tk.Label(root, text="Нажмите кнопку для загрузки...", font=("Verdana", 11, "normal"))
result_label.pack(pady=20)

root.mainloop()