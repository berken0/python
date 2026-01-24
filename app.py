from tkinter import Tk, Label, Button, Entry, StringVar, messagebox, Frame
import requests
class WeatherApp:
    def __init__(self, master):
        self.master = master
        master.title("Weather App")
        master.geometry("300x200")
        self.api.key = "820f7c1f3f25ad1890c32b2fb8aae5cd"
        self.city_name = StringVar()
        self.frame = Frame(master)
        self.frame.pack(pady=20)
        self.label = Label(self.frame, text="Enter City Name:")
        self.label.pack()
        self.entry = Entry(self.frame, textvariable=self.city_name)
        self.entry.pack()
        self.get_weather_button = Button(self.frame, text="Get Weather", command=self.get_weather)
        self.get_weather_button.pack(pady=10)
        self.result_label = Label(self.frame, text="")
        self.result_label.pack()

        def get_weather(self):
            city = self.city_name.get()
            if not city:
                messagebox.showwarning("Input Error", "Please enter a city name.")
                return
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric"
            try: 
                response = requests.get(url)
                response.raise_for_status()
                data = response.json()
                if data["cod"] != 200:
                    messagebox.showwarning("Error", f"City not found: {city}")
                    return
                weather = data["weather"][0]["description"]
                temperature = data["main"]["temp"]
                self.result_label.config(text=f"Weather: {weather}/nTemperature: {temperature}°C")
            except requests.exceptions.RequestException as e:
                messagebox.showwarning("Error", f"An error occured: {e}")
                if __name__ == "__main__":
                    root = Tk()
                    app =WeatherApp(root)
                    root.mainloop()
